from rest_framework import generics

from .models import Task
from .serializers import TaskSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/tasks/  - list tasks
    POST /api/tasks/  - create a new task

    """

    queryset = Task.objects.all()
    serializer_class = TaskSerializer


class TaskRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/tasks/<id>/ -> retrieve a single task
    PUT    /api/tasks/<id>/ -> full update
    PATCH  /api/tasks/<id>/ -> partial update
    DELETE /api/tasks/<id>/ -> delete
    """

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

