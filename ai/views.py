from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from api.models import Order, FraudFlag, MenuItem
from .fraud import detect_fraud  # Placeholder function
from .recommendations import get_recommendations  # Placeholder

class RecommendationView(APIView):
    def get(self, request, id):
        recs = get_recommendations(id)  # e.g., based on past orders
        return Response(recs)

class FraudCheckView(APIView):
    def get(self, request, order_id):
        score = detect_fraud(order_id)
        return Response({'score': score})