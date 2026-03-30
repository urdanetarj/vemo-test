from django.core.mail import send_mail

from operations.models import Operation


class OperationService:
    MULTIPLIERS = {
        "transfer": 0.07,
        "payment": 0.05,
        "withdrawal": 0.09,
    }

    @classmethod
    def calculate_carbon_score(cls, amount, operation_type):
        multiplier = cls.MULTIPLIERS.get(operation_type.strip().lower(), 0.06)
        return round(float(amount) * multiplier, 2)

    @classmethod
    def create_operation(cls, validated_data):
        validated_data["carbon_score"] = cls.calculate_carbon_score(
            validated_data["amount"],
            validated_data["type"],
        )
        operation = Operation.objects.create(**validated_data)
        cls.send_operation_created_email(operation)
        return operation

    @staticmethod
    def send_operation_created_email(operation):
        send_mail(
            subject=f"Operacion creada: {operation.operation_id}",
            message=(
                "Tu operacion fue creada correctamente.\n\n"
                f"ID: {operation.operation_id}\n"
                f"Tipo: {operation.type}\n"
                f"Monto: {operation.amount}\n"
                f"Carbon score: {operation.carbon_score}\n"
            ),
            from_email=None,
            recipient_list=[operation.user_email],
            fail_silently=False,
        )
