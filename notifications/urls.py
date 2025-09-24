from django.urls import path
from .views import FCMTokenView

urlpatterns = [
    path('<int:id>/fcm-token/', FCMTokenView.as_view()),
]