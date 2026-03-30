from django.db.models import QuerySet

from core.models import Task


class TaskService:
    @staticmethod
    def list_tasks() -> QuerySet[Task]:
        return Task.objects.all()

    @staticmethod
    def create_task(validated_data: dict) -> Task:
        return Task.objects.create(**validated_data)

    @staticmethod
    def update_task(task: Task, validated_data: dict) -> Task:
        for field, value in validated_data.items():
            setattr(task, field, value)
        task.save()
        return task

    @staticmethod
    def delete_task(task: Task) -> None:
        task.delete()
