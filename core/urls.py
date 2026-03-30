from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import TaskViewSet, healthcheck, home

router = DefaultRouter()
router.register("tasks", TaskViewSet, basename="tasks")

urlpatterns = [
    path("", home, name="home"),
    path("health/", healthcheck, name="healthcheck"),
    path("api/", include(router.urls)),
]
