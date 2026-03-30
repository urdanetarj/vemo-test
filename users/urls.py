from django.urls import path

from users.views import PublicLoginView

urlpatterns = [
    path("public/auth/login/", PublicLoginView.as_view(), name="public-login"),
]
