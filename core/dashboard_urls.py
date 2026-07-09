from django.urls import path

from core import views as core_views
from foods import views as food_views


app_name = "dashboard"

urlpatterns = [
    path("", core_views.dashboard_home, name="home"),
    path("foods/", core_views.dashboard_foods, name="foods"),
    path("foods/add/", food_views.food_create, name="food_create"),
    path("foods/<str:food_id>/edit/", food_views.food_update, name="food_update"),
    path("foods/<str:food_id>/delete/", food_views.food_delete, name="food_delete"),
    path("users/", core_views.dashboard_users, name="users"),
    path("orders/", core_views.dashboard_orders, name="orders"),
    path("predictions/", core_views.dashboard_predictions, name="predictions"),
]
