from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from tasks.models import Task
from .serializers import TaskSerializer
from .pagination import TaskPagination


class TaskViewSet(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = TaskPagination
    

    # def get_queryset(self):
    #     return Task.objects.filter(user=self.request.user)
    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)
        print("Total tasks:", queryset.count())
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)