from django import template
from django.db.models import Count
from django.utils.safestring import mark_safe
import markdown
from ..models import Note

register = template.Library()


@register.simple_tag
def total_notes():
    return Note.published.count()


@register.inclusion_tag('notes/latest_notes.html')
def show_latest_notes(count=5):
    latest_notes = Note.published.order_by('-publish')[:count]
    return {'latest_notes': latest_notes}


@register.simple_tag
def get_most_commented_notes(count=5):
    return Note.published.annotate(total_comments=Count('comments')).order_by('-total_comments')[:count]


@register.filter(name='markdown')
def markdown_format(text):
    return mark_safe(markdown.markdown(text))