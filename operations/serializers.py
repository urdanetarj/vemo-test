from rest_framework import serializers

from operations.models import Operation
from operations.services import OperationService


class OperationCreateSerializer(serializers.ModelSerializer):
    carbon_score = serializers.FloatField(read_only=True)

    class Meta:
        model = Operation
        fields = [
            "id",
            "operation_id",
            "type",
            "amount",
            "carbon_score",
            "user_email",
            "created_at",
        ]
        read_only_fields = ["id", "carbon_score", "created_at"]

    def create(self, validated_data):
        return OperationService.create_operation(validated_data)
