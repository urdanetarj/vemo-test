from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from operations.models import Operation
from operations.serializers import OperationCreateSerializer


class OperationApiView(APIView):
    permission_classes = [AllowAny]
    @extend_schema(
        summary="Listar operaciones",
        responses={200: OperationCreateSerializer(many=True)},
        tags=["Operations"],
    )
    def get(self, request):
        operations = Operation.objects.all().order_by("-created_at")
        serializer = OperationCreateSerializer(operations, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @extend_schema(
        summary="Crear una operacion",
        request=OperationCreateSerializer,
        responses={201: OperationCreateSerializer},
        tags=["Operations"],
    )
    def post(self, request):
        serializer = OperationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        operation = serializer.save()
        return Response(
            OperationCreateSerializer(operation).data,
            status=status.HTTP_201_CREATED,
        )
