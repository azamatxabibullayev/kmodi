from django.conf import settings


def google_login(request):
    return {'google_login_enabled': bool(settings.SOCIAL_AUTH_GOOGLE_OAUTH2_KEY)}
