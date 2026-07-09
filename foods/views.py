from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import redirect, render

from core.mongo_utils import get_document_or_404
from foods.forms import FoodForm
from foods.mongo_documents import Food
from foods.services import seed_foods_if_empty


def food_list(request):
    seed_foods_if_empty()
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()
    foods = Food.objects
    if query:
        foods = foods.filter(name__icontains=query)
    if category:
        foods = foods.filter(category=category)
    categories = sorted(Food.objects.distinct("category"))
    return render(request, "foods/list.html", {"foods": list(foods), "categories": categories, "query": query, "category": category})


def staff_required(view):
    return login_required(user_passes_test(lambda u: u.is_staff)(view))


@staff_required
def food_create(request):
    form = FoodForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Food item added.")
        return redirect("dashboard:foods")
    return render(request, "dashboard/food_form.html", {"form": form, "title": "Add Food"})


@staff_required
def food_update(request, food_id):
    food = get_document_or_404(Food, id=food_id)
    form = FoodForm(request.POST or None, request.FILES or None, instance=food)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Food item updated.")
        return redirect("dashboard:foods")
    return render(request, "dashboard/food_form.html", {"form": form, "title": "Update Food"})


@staff_required
def food_delete(request, food_id):
    food = get_document_or_404(Food, id=food_id)
    if request.method == "POST":
        food.delete()
        messages.success(request, "Food item deleted.")
        return redirect("dashboard:foods")
    return render(request, "dashboard/confirm_delete.html", {"object": food, "cancel_url": "dashboard:foods"})
