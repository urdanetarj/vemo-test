from django.http import JsonResponse
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Task
from .serializers import TaskSerializer
from .services import TaskService


def home(request):
    return JsonResponse(
        {
            "message": "Proyecto Django listo para live coding",
            "status": "ok",
        }
    )


def healthcheck(request):
    return JsonResponse({"healthy": True})


@extend_schema_view(
    list=extend_schema(summary="Listar tareas", tags=["Tasks"]),
    retrieve=extend_schema(summary="Obtener detalle de tarea", tags=["Tasks"]),
    create=extend_schema(summary="Crear tarea", tags=["Tasks"]),
    update=extend_schema(summary="Actualizar tarea", tags=["Tasks"]),
    destroy=extend_schema(summary="Eliminar tarea", tags=["Tasks"]),
)
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

    def get_queryset(self):
        return TaskService.list_tasks()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = TaskService.create_task(serializer.validated_data)
        output_serializer = self.get_serializer(task)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        task = self.get_object()
        serializer = self.get_serializer(task, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        task = TaskService.update_task(task, serializer.validated_data)
        return Response(self.get_serializer(task).data, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        TaskService.delete_task(task)
        return Response(status=status.HTTP_204_NO_CONTENT)
