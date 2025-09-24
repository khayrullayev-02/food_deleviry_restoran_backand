from django.urls import path
from .views import ChatHistoryView

urlpatterns = [
    path('<int:id>/history/', ChatHistoryView.as_view()),
]