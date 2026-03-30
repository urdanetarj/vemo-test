from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


User = get_user_model()


class Command(BaseCommand):
    help = "Crea o actualiza un usuario demo para probar login publico."

    def handle(self, *args, **options):
        user, created = User.objects.update_or_create(
            email="demo@example.com",
            defaults={"username": "demo"},
        )
        user.set_password("demo1234")
        user.save()

        action = "creado" if created else "actualizado"
        self.stdout.write(self.style.SUCCESS(f"Usuario demo {action}: demo@example.com / demo1234"))
