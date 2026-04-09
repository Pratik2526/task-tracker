from rest_framework import serializers
from .models import Task 
from accounts.serializer import RegisterSerializer


class TaskSerializer(serializers.ModelSerializer):

    description = serializers.CharField(required=True, allow_blank=False)
    class Meta:
        model = Task
        fields = ['id', 'description','status', 'createdAt', 'updatedAt', 'user']
        read_only_fields = ['id', 'createdAt', 'updatedAt', 'user']