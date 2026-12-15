from django.conf import settings
from django.contrib import admin
from django.contrib.auth.decorators import login_required
from django.urls import include, path, re_path
from django.views.i18n import set_language
from django.views.static import serve

urlpatterns = [
    path('ad/', admin.site.urls),
    path('i18n/setlang/', set_language, name='set_language'),
    path('', include('main.urls')),
    path('users/', include('users.urls')),
    path('dashboard/', include(('dashboard.urls', 'dashboard'), namespace='dashboard')),
    path('oauth/', include('social_django.urls', namespace='social')),
    re_path(
        rf'^{settings.MEDIA_URL.lstrip("/")}(?P<path>.*)$',
        login_required(serve),
        {'document_root': settings.MEDIA_ROOT},
    ),
]
