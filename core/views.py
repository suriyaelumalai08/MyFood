from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render

from core.forms import ContactForm
from foods.mongo_documents import Food
from foods.services import seed_foods_if_empty
from orders.mongo_documents import Order, PredictionHistory


def home(request):
    seed_foods_if_empty()
    foods = list(Food.objects[:6])
    return render(request, "core/home.html", {"foods": foods})


def about(request):
    return render(request, "core/about.html")


def contact(request):
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        messages.success(request, "Thanks! Your message has been received.")
        form = ContactForm()
    return render(request, "core/contact.html", {"form": form})


def staff_required(view):
    return login_required(user_passes_test(lambda u: u.is_staff)(view))


@staff_required
def dashboard_home(request):
    User = get_user_model()
    context = {
        "food_count": Food.objects.count(),
        "order_count": Order.objects.count(),
        "prediction_count": PredictionHistory.objects.count(),
        "user_count": User.objects.count(),
    }
    return render(request, "dashboard/home.html", context)


@staff_required
def dashboard_foods(request):
    return render(request, "dashboard/foods.html", {"foods": Food.objects})


@staff_required
def dashboard_users(request):
    User = get_user_model()
    return render(request, "dashboard/users.html", {"users": User.objects.order_by("-date_joined")})


@staff_required
def dashboard_orders(request):
    return render(request, "dashboard/orders.html", {"orders": Order.objects})


@staff_required
def dashboard_predictions(request):
    return render(request, "dashboard/predictions.html", {"predictions": PredictionHistory.objects})
