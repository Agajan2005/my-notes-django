from django.urls import path
from . import views
from .feeds import LatestNotesFeed

app_name = 'notes'

urlpatterns = [
    path('', views.note_list, name='note_list'),
    path('tag/<slug:tag_slug>/', views.note_list, name='note_list_by_tag'),
    path('<int:year>/<int:month>/<int:day>/<slug:slug>/', views.note_detail, name='note_detail'),
    path('<int:note_id>/share/', views.note_share, name='note_share'),
    path('<int:note_id>/comment/', views.note_comment, name='note_comment'),
    path('feed/', LatestNotesFeed(), name='note_feed'),
    path('search/', views.note_search, name='note_search'),
]