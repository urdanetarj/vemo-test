import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Task


def home(request):
    return JsonResponse(
        {
            "message": "Proyecto Django listo para live coding",
            "status": "ok",
        }
    )


def healthcheck(request):
    return JsonResponse({"healthy": True})


def serialize_task(task):
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "is_completed": task.is_completed,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
    }


def parse_json_body(request):
    try:
        return json.loads(request.body or "{}"), None
    except json.JSONDecodeError:
        return None, JsonResponse({"error": "Invalid JSON body"}, status=400)


@csrf_exempt
def tasks_collection(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        return JsonResponse({"results": [serialize_task(task) for task in tasks]})

    if request.method == "POST":
        payload, error_response = parse_json_body(request)
        if error_response:
            return error_response

        title = (payload.get("title") or "").strip()
        if not title:
            return JsonResponse({"error": "The 'title' field is required"}, status=400)

        task = Task.objects.create(
            title=title,
            description=(payload.get("description") or "").strip(),
            is_completed=bool(payload.get("is_completed", False)),
        )
        return JsonResponse(serialize_task(task), status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def task_detail(request, task_id):
    try:
        task = Task.objects.get(pk=task_id)
    except Task.DoesNotExist:
        return JsonResponse({"error": "Task not found"}, status=404)

    if request.method == "GET":
        return JsonResponse(serialize_task(task))

    if request.method == "PUT":
        payload, error_response = parse_json_body(request)
        if error_response:
            return error_response

        title = (payload.get("title") or "").strip()
        if not title:
            return JsonResponse({"error": "The 'title' field is required"}, status=400)

        task.title = title
        task.description = (payload.get("description") or "").strip()
        task.is_completed = bool(payload.get("is_completed", False))
        task.save()
        return JsonResponse(serialize_task(task))

    if request.method == "DELETE":
        task.delete()
        return JsonResponse({}, status=204)

    return JsonResponse({"error": "Method not allowed"}, status=405)
