from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from users.serializers import PublicLoginSerializer


class PublicLoginView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Login publico",
        request=PublicLoginSerializer,
        responses={200: PublicLoginSerializer},
        tags=["Auth"],
    )
    def post(self, request):
        serializer = PublicLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(
            {
                "access": serializer.validated_data["access"],
                "refresh": serializer.validated_data["refresh"],
                "user": {
                    "id": serializer.validated_data["user"].id,
                    "email": serializer.validated_data["user"].email,
                    "username": serializer.validated_data["user"].username,
                },
            },
            status=status.HTTP_200_OK,
        )
