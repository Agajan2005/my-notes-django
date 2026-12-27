from django.contrib.sitemaps import Sitemap
from .models import Note


class NoteSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        return Note.published.all()

    def lastmod(self, obj):
        return obj.updated