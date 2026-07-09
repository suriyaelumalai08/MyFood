from django.urls import path

from orders import views


app_name = "orders"

urlpatterns = [
    path("food/<str:food_id>/", views.create_order, name="create"),
    path("result/<str:order_id>/", views.order_result, name="result"),
    path("my-orders/", views.my_orders, name="history"),
]
