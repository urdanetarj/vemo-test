from django.urls import path

from operations.views import OperationApiView

urlpatterns = [
    path("api/operations/", OperationApiView.as_view(), name="operation-list-create"),
]
