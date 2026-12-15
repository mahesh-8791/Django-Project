from django.conf import settings


def feature_flags(request):
    return {
        'ALLOW_SIGNUP': settings.ALLOW_SIGNUP,
        'ALLOW_PASSWORD_RESET': settings.ALLOW_PASSWORD_RESET,
    }