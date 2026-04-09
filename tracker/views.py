from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated 
from.models import Task
from .serializer import TaskSerializer
from tracker import serializer


class TaskListCreateView(APIView):
    permission_classes = [IsAuthenticated]  


    def get(self, request):
        try:
            user = request.user
            status = request.query_params.get('status')
            tasks = Task.objects.filter(user=user)
            if status:
                tasks = tasks.filter(status=status)
            serializer = TaskSerializer(tasks, many=True)
            return Response(serializer.data, status=200)
        except Exception as e:
            return Response({'error': str(e)}, status=500)

    def post(self, request):
        try:
            serializer = TaskSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(user=request.user)
                return Response(serializer.data, status=201)
            return Response(serializer.errors, status=400)
        except Exception as e:
            return Response({'error': str(e)}, status=500)


class TaskUpdateDelteView(APIView):

    permission_classes = [IsAuthenticated] 
 

    def get_object(self, id):
        try:
            return Task.objects.get(id=id)
        except Task.DoesNotExist:
            return None

    def put(self, request, id):
        try:
            task = self.get_object(id)
            if not task:
                return Response({'error': 'Task not found'}, status=404)
            serializer = TaskSerializer(task, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({"message": "status update successfully"}, status=201)
            return Response(serializer.errors, status=400)
        except Exception as e:
            return Response({'error': str(e)}, status=500)

    def delete(self, request, id):
        try:
            task = self.get_object(id)
            if not task:
                return Response({'error': 'Task not found'}, status=404)
            task.delete()
            return Response({"message": "Task deleted successfully"}, status=204)
        except Exception as e:
            return Response({'error': str(e)}, status=500) 



class GenericListCreateView(generics.ListAPIView,generics.CreateAPIView):
    queryset = Task.objects.all() 
    serializer_class = TaskSerializer  
    permission_classes = [IsAuthenticated]


    def perform_create(self, serializer):
    # This automatically assigns the logged-in user to the task
        serializer.save(user=self.request.user) 


class GenericUpdateDeleteView(generics.UpdateAPIView, generics.DestroyAPIView):
    queryset = Task.objects.all() 
    serializer_class = TaskSerializer
    lookup_field = 'id'
    permission_classes = [IsAuthenticated]