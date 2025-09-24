from django.urls import path
from .views import SalesAnalyticsView, HeatmapAnalyticsView, DriverPerformanceView

urlpatterns = [
    path('sales/', SalesAnalyticsView.as_view()),
    path('heatmap/', HeatmapAnalyticsView.as_view()),
    path('performance/drivers/', DriverPerformanceView.as_view()),
]