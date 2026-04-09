import uuid
from django.db import models
from django.conf import settings

class Task(models.Model):

    STATUS_CHOICES = [
        ('todo', 'Todo'),
        ('in-progress', 'In Progress'),
        ('done', 'Done'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    description = models.CharField(max_length=255,blank=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')

    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True) 

    def __str__(self):
        return self.description

