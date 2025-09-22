from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('rosetta/', include('rosetta.urls')),  # Optional: translation UI
    path('i18n/setlang/', include('django.conf.urls.i18n')),  # For language switching
]

urlpatterns += i18n_patterns(
    path('admin/', admin.site.urls),
    path('', include('myApp.urls')),
    prefix_default_language=False  # This removes /en/
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
