from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from orders.models import Order, Delivery
from .models import HeatmapEvent
from django.db.models import Sum, Count, Avg
from django.utils.dateparse import parse_datetime

class SalesAnalyticsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        from_date = parse_datetime(request.query_params.get('from', ''))
        to_date = parse_datetime(request.query_params.get('to', ''))
        if not from_date or not to_date:
            return Response({'error': 'Dates required'}, status=400)
        queryset = Order.objects.filter(created_at__range=[from_date, to_date])
        total_sales = queryset.aggregate(Sum('final_price'))['final_price__sum'] or 0
        order_count = queryset.count()
        return Response({'total_sales': total_sales, 'order_count': order_count})

class HeatmapAnalyticsView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        from_date = parse_datetime(request.query_params.get('from', ''))
        to_date = parse_datetime(request.query_params.get('to', ''))
        events = HeatmapEvent.objects.filter(created_at__range=[from_date, to_date])
        data = [{'lat': e.lat, 'lng': e.lng} for e in events]
        return Response({'heatmap_data': data})

class DriverPerformanceView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        drivers = Delivery.objects.values('courier__username').annotate(
            total_deliveries=Count('id'),
            avg_rating=Avg('rating'),
            avg_time=Avg('finished_at' - 'started_at')
        )
        return Response(list(drivers))