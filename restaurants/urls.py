from django.urls import path
from .views import RestaurantListCreateView, RestaurantDetailView, MenuListView, MenuCreateView

app_name = "restaurants"

urlpatterns = [
    # GET → restoranlar ro‘yxati, POST → yangi restoran yaratish
    path('', RestaurantListCreateView.as_view(), name="restaurant-list-create"),

    # GET, PUT, DELETE → bitta restoran
    path('<int:id>/', RestaurantDetailView.as_view(), name="restaurant-detail"),

    # GET → restoranning menyusi
    path('<int:id>/menu/', MenuListView.as_view(), name="menu-list"),

    # POST → restoranga yangi menyu qo‘shish
    path('<int:id>/menu/create/', MenuCreateView.as_view(), name="menu-create"),
]
