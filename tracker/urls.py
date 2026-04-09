from django.urls import path  
from .views import TaskListCreateView, TaskUpdateDelteView, GenericListCreateView, GenericUpdateDeleteView  


urlpatterns = [
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<uuid:id>/', TaskUpdateDelteView.as_view(), name='task-update-delete'),
    path('generic-tasks/', GenericListCreateView.as_view(), name='generic-task-list-create'),
    path('generic-tasks/<uuid:id>/', GenericUpdateDeleteView.as_view(), name='generic-task-update-delete'), 

]