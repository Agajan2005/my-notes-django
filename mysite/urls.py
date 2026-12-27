from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import path, include
from notes.sitemaps import NoteSitemap

sitemaps = {'notes': NoteSitemap}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('notes/', include('notes.urls', namespace='notes')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
]