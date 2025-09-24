from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAdminUser
from api.models import Restaurant, MenuItem
from .serializers import RestaurantSerializer, MenuItemSerializer
from api.permissions import IsOwnerOrAdmin  # We'll define permissions later

class RestaurantListCreateView(generics.ListCreateAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class RestaurantDetailView(generics.RetrieveAPIView):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

class MenuListView(generics.ListAPIView):
    serializer_class = MenuItemSerializer

    def get_queryset(self):
        return MenuItem.objects.filter(restaurant_id=self.kwargs['id'])

class MenuCreateView(generics.CreateAPIView):
    serializer_class = MenuItemSerializer
    permission_classes = [IsOwnerOrAdmin]

    def perform_create(self, serializer):
        restaurant = Restaurant.objects.get(id=self.kwargs['id'])
        if restaurant.owner != self.request.user:
            raise PermissionDenied
        serializer.save(restaurant=restaurant)