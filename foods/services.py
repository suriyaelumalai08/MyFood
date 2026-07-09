import base64
import json
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

from django.conf import settings

from foods.mongo_documents import Food


SAMPLE_FOODS = [
    ("Paneer Tikka Bowl", "Spice Street", "North Indian", "189.00", 4.7, "24.00"),
    ("Margherita Pizza", "Urban Crust", "Pizza", "249.00", 4.6, "35.00"),
    ("Veg Burger", "Grill House", "Fast Food", "129.00", 4.4, "20.00"),
    ("Chicken Biryani", "Royal Pot", "Biryani", "299.00", 4.8, "30.00"),
    ("Chocolate Shake", "Cream Corner", "Beverages", "119.00", 4.5, "15.00"),
    ("Masala Dosa", "South Leaf", "South Indian", "99.00", 4.6, "18.00"),
]

JSON_FOODS_PATH = Path(settings.BASE_DIR) / "FOOD_DELIVERY_APP.item.json"
JSON_IMAGE_DIR = settings.MEDIA_ROOT / "foods" / "json"


def _parse_price(value):
    cleaned = re.sub(r"[^\d.]", "", str(value or "0"))
    try:
        return Decimal(cleaned or "0").quantize(Decimal("0.01"))
    except InvalidOperation:
        return Decimal("0.00")


def _decode_food_image(item):
    image_data = item.get("image")
    object_id = item.get("_id", {}).get("$oid")
    if not image_data or not object_id:
        return ""

    JSON_IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    image_path = JSON_IMAGE_DIR / f"{object_id}.jpg"
    if not image_path.exists():
        image_path.write_bytes(base64.b64decode(image_data))
    return f"foods/json/{image_path.name}"


def sync_json_foods():
    if not JSON_FOODS_PATH.exists():
        return

    with JSON_FOODS_PATH.open(encoding="utf-8") as json_file:
        items = json.load(json_file)

    for item in items:
        name = item.get("Food_name", "").strip()
        restaurant = item.get("Hotal_name", "").strip()
        if not name or not restaurant:
            continue

        food = Food.objects(name=name, restaurant_name=restaurant).first() or Food(
            name=name,
            restaurant_name=restaurant,
        )
        food.category = item.get("category") or "Food"
        food.price = _parse_price(item.get("Price"))
        food.rating = float(item.get("rating") or 4.5)
        food.delivery_charge = _parse_price(item.get("delivery_charge"))
        food.image = _decode_food_image(item)
        food.description = item.get("description") or "Freshly prepared and ready for fast delivery."
        food.latitude = item.get("latitude", "")
        food.longitude = item.get("longitude", "")
        food.save()


def seed_foods_if_empty():
    sync_json_foods()
    if Food.objects.count():
        return
    for name, restaurant, category, price, rating, charge in SAMPLE_FOODS:
        Food(
            name=name,
            restaurant_name=restaurant,
            category=category,
            price=Decimal(price),
            rating=rating,
            delivery_charge=Decimal(charge),
            description="Freshly prepared and packed for fast delivery.",
        ).save()
