import random
from uuid import uuid4

from django.core.management.base import BaseCommand

from operations.models import Operation
from operations.services import OperationService


class Command(BaseCommand):
    help = "Crea operaciones de prueba."

    def add_arguments(self, parser):
        parser.add_argument("--count", type=int, default=10, help="Cantidad de operaciones a crear.")
        parser.add_argument(
            "--clear",
            action="store_true",
            help="Borra las operaciones existentes antes de sembrar.",
        )

    def handle(self, *args, **options):
        count = options["count"]
        clear = options["clear"]

        if clear:
            deleted_count, _ = Operation.objects.all().delete()
            self.stdout.write(self.style.WARNING(f"Se borraron {deleted_count} operaciones existentes."))

        operation_types = ["transfer", "payment", "withdrawal"]
        domains = ["example.com", "vemo.com", "test.com"]

        for index in range(count):
            operation_type = random.choice(operation_types)
            amount = round(random.uniform(10, 1500), 2)
            Operation.objects.create(
                operation_id=f"op_{uuid4().hex[:10]}",
                type=operation_type,
                amount=amount,
                carbon_score=OperationService.calculate_carbon_score(amount, operation_type),
                user_email=f"user{index + 1}@{random.choice(domains)}",
            )

        self.stdout.write(self.style.SUCCESS(f"Se crearon {count} operaciones de prueba."))
