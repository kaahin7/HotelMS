from django.conf import settings
from django.shortcuts import redirect
from django.urls import reverse


class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            return self.get_response(request)

        login_path = reverse(settings.LOGIN_URL)
        if request.path.startswith(login_path) or request.path.startswith('/static/') or request.path.startswith('/media/'):
            return self.get_response(request)

        return redirect(f"{login_path}?next={request.path}")
