"app routes "
from django.urls import path

from .views import TaskListCreateView, TaskRetrieveUpdateDestroyView

app_name = "api"

urlpatterns = [
    path("tasks/", TaskListCreateView.as_view(), name="task-list-create"),
    path("tasks/<int:pk>/", TaskRetrieveUpdateDestroyView.as_view(), name="task-detail"),
]

