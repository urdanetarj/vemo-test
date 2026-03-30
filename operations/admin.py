from django.contrib import admin
from django.contrib.admin import register

from operations.models import Operation


# Register your models here.

@register(Operation)
class OperationAdmin(admin.ModelAdmin):
    pass