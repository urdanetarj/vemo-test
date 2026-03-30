from django.db import models

# Create your models here.

class Operation(models.Model):

    operation_id = models.CharField(max_length=255)
    type = models.CharField(max_length=255)
    amount = models.FloatField()
    carbon_score = models.FloatField()
    user_email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

