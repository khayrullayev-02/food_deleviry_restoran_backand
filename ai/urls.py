from django.urls import path
from .views import RecommendationView, FraudCheckView

urlpatterns = [
    path('recommendations/user/<int:id>/', RecommendationView.as_view()),
    path('fraud/check/<int:order_id>/', FraudCheckView.as_view()),
]