from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from fcm_django.models import FCMDevice

class FCMTokenView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        device = FCMDevice.objects.create(
            registration_id=request.data['token'],
            user=request.user,
            type='android'  # or ios
        )
        return Response({'success': True})