from django.utils import timezone
from mongoengine import DateTimeField, DecimalField, Document, FloatField, StringField


class Food(Document):
    name = StringField(required=True, max_length=120)
    restaurant_name = StringField(required=True, max_length=160)
    category = StringField(required=True, max_length=80)
    price = DecimalField(required=True, precision=2)
    rating = FloatField(default=4.5)
    delivery_charge = DecimalField(default=0, precision=2)
    image = StringField()
    description = StringField()
    latitude = StringField()
    longitude = StringField()
    created_at = DateTimeField(default=timezone.now)
    updated_at = DateTimeField(default=timezone.now)

    meta = {"collection": "Foods", "ordering": ["-created_at"], "indexes": ["name", "category"]}

    def __str__(self):
        return self.name
