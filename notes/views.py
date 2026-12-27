from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.core.mail import send_mail
from django.db.models import Count, Q
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from taggit.models import Tag
from .models import Note
from .forms import EmailNoteForm, CommentForm, SearchForm


def note_list(request, tag_slug=None):
    notes_list = Note.published.all()
    tag = None
    if tag_slug:
        tag = get_object_or_404(Tag, slug=tag_slug)
        notes_list = notes_list.filter(tags__in=[tag])

    paginator = Paginator(notes_list, 3)
    page_number = request.GET.get('page', 1)
    try:
        notes = paginator.page(page_number)
    except PageNotAnInteger:
        notes = paginator.page(1)
    except EmptyPage:
        notes = paginator.page(paginator.num_pages)

    return render(request, 'notes/list.html', {'notes': notes, 'tag': tag})


def note_detail(request, year, month, day, slug):
    note = get_object_or_404(
        Note,
        status=Note.Status.PUBLISHED,
        slug=slug,
        publish__year=year,
        publish__month=month,
        publish__day=day
    )
    comments = note.comments.filter(active=True)
    form = CommentForm()

    # Похожие заметки по тегам
    note_tags_ids = note.tags.values_list('id', flat=True)
    similar_notes = Note.published.filter(tags__in=note_tags_ids).exclude(id=note.id)
    similar_notes = similar_notes.annotate(same_tags=Count('tags')).order_by('-same_tags', '-publish')[:4]

    return render(request, 'notes/detail.html', {
        'note': note,
        'comments': comments,
        'form': form,
        'similar_notes': similar_notes
    })


def note_share(request, note_id):
    note = get_object_or_404(Note, id=note_id, status=Note.Status.PUBLISHED)
    sent = False
    if request.method == 'POST':
        form = EmailNoteForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            note_url = request.build_absolute_uri(note.get_absolute_url())
            subject = f"{cd['name']} рекомендует заметку: {note.title}"
            message = f"Прочитайте заметку «{note.title}» по ссылке: {note_url}\n\nКомментарий: {cd['comments']}"
            send_mail(subject, message, cd['email'], [cd['to']])
            sent = True
    else:
        form = EmailNoteForm()
    return render(request, 'notes/share.html', {'note': note, 'form': form, 'sent': sent})


@require_POST
def note_comment(request, note_id):
    note = get_object_or_404(Note, id=note_id, status=Note.Status.PUBLISHED)
    comment = None
    form = CommentForm(data=request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.note = note
        comment.save()
    return render(request, 'notes/comment.html', {'note': note, 'form': form, 'comment': comment})


def note_search(request):
    form = SearchForm()
    query = None
    results = []
    if 'query' in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            query = form.cleaned_data['query']
            results = Note.published.filter(
                Q(title__icontains=query) | Q(body__icontains=query)
            )
    return render(request, 'notes/search.html', {'form': form, 'query': query, 'results': results})