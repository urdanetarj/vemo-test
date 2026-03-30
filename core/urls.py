from django.urls import path

from .views import healthcheck, home, task_detail, tasks_collection

urlpatterns = [
    path("", home, name="home"),
    path("health/", healthcheck, name="healthcheck"),
    path("api/tasks/", tasks_collection, name="tasks-collection"),
    path("api/tasks/<int:task_id>/", task_detail, name="task-detail"),
]
