from django.urls import path,include
from .views import ApiTaskListView,ApiTaskDetailView

app_name = "api_v1"

urlpatterns = [
    path("",ApiTaskListView.as_view(), name="task_list"),
    path("<int:pk>/", ApiTaskDetailView.as_view(), name="task_detail"),
]
