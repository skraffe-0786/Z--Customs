
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from django.contrib.sitemaps.views import sitemap
from Detailing_Website.sitemaps import StaticViewSitemap



urlpatterns = [
    path('admin/', admin.site.urls),

    path(
        'sitemap.xml',
        sitemap,
        {'sitemaps': {'static': StaticViewSitemap}},
        name='django.contrib.sitemaps.views.sitemap'
    ),

    path('', include('Detailing_Website.urls')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
