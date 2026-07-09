import random
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from core.mongo_utils import get_document_or_404
from foods.mongo_documents import Food
from orders.forms import OrderPredictionForm
from orders.mongo_documents import Order, PredictionHistory
from prediction.services import predict_delivery_minutes

WEATHER_OPTIONS = ["clear", "windy", "foggy", "rainy"]
VEHICLE_OPTIONS = ["bike", "scooter", "car", "bicycle"]


@login_required
def create_order(request, food_id):
    food = get_document_or_404(Food, id=food_id)
    form = OrderPredictionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        delivery_address = form.cleaned_data["delivery_address"]

        # Randomly pick environmental conditions
        weather = random.choice(WEATHER_OPTIONS)
        vehicle_type = random.choice(VEHICLE_OPTIONS)
        distance = round(random.uniform(1.0, 15.0), 2)

        estimated = predict_delivery_minutes(distance, weather, vehicle_type)

        inputs = {
            "restaurant": food.restaurant_name,
            "delivery_address": delivery_address,
            "distance": distance,
            "weather": weather.capitalize(),
            "vehicle_type": vehicle_type.capitalize(),
        }

        order = Order(
            user_id=request.user.id,
            user_email=request.user.email,
            food=food,
            food_name=food.name,
            restaurant=food.restaurant_name,
            inputs=inputs,
            estimated_time=estimated,
        ).save()
        PredictionHistory(
            user_id=request.user.id,
            user_email=request.user.email,
            food_name=food.name,
            restaurant=food.restaurant_name,
            prediction_inputs=inputs,
            estimated_time=estimated,
        ).save()
        return redirect("orders:result", order_id=str(order.id))
    return render(request, "orders/order_form.html", {"form": form, "food": food})


@login_required
def order_result(request, order_id):
    order = get_document_or_404(Order, id=order_id, user_id=request.user.id)
    arrival = order.created_at + timedelta(minutes=order.estimated_time)
    return render(request, "orders/result.html", {"order": order, "arrival": arrival})


@login_required
def my_orders(request):
    orders = Order.objects(user_id=request.user.id)
    return render(request, "orders/history.html", {"orders": orders})
