from decimal import Decimal

from django import forms
from django.conf import settings

from foods.mongo_documents import Food


class FoodForm(forms.Form):
    name = forms.CharField(max_length=120)
    restaurant_name = forms.CharField(max_length=160)
    category = forms.CharField(max_length=80)
    price = forms.DecimalField(min_value=Decimal("0.00"), decimal_places=2)
    rating = forms.FloatField(min_value=0, max_value=5)
    delivery_charge = forms.DecimalField(min_value=Decimal("0.00"), decimal_places=2)
    image = forms.ImageField(required=False)
    description = forms.CharField(required=False, widget=forms.Textarea(attrs={"rows": 3}))

    def __init__(self, *args, instance=None, **kwargs):
        self.instance = instance
        super().__init__(*args, **kwargs)
        if instance and not self.is_bound:
            self.initial.update(
                {
                    "name": instance.name,
                    "restaurant_name": instance.restaurant_name,
                    "category": instance.category,
                    "price": instance.price,
                    "rating": instance.rating,
                    "delivery_charge": instance.delivery_charge,
                    "description": instance.description,
                }
            )

    def save(self):
        food = self.instance or Food()
        for field in ["name", "restaurant_name", "category", "price", "rating", "delivery_charge", "description"]:
            setattr(food, field, self.cleaned_data[field])
        uploaded = self.cleaned_data.get("image")
        if uploaded:
            folder = settings.MEDIA_ROOT / "foods"
            folder.mkdir(parents=True, exist_ok=True)
            filename = f"{food.id or 'new'}_{uploaded.name}".replace(" ", "_")
            path = folder / filename
            with path.open("wb+") as destination:
                for chunk in uploaded.chunks():
                    destination.write(chunk)
            food.image = f"foods/{filename}"
        food.save()
        return food
