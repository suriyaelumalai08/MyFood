from django.utils import timezone
from mongoengine import DateTimeField, DictField, Document, FloatField, IntField, ReferenceField, StringField

from foods.mongo_documents import Food


class Order(Document):
    user_id = IntField(required=True)
    user_email = StringField(required=True)
    food = ReferenceField(Food)
    food_name = StringField(required=True)
    restaurant = StringField(required=True)
    inputs = DictField(required=True)
    estimated_time = FloatField(required=True)
    created_at = DateTimeField(default=timezone.now)

    meta = {"collection": "Orders", "ordering": ["-created_at"], "indexes": ["user_id", "user_email"]}


class PredictionHistory(Document):
    user_id = IntField(required=True)
    user_email = StringField(required=True)
    food_name = StringField(required=True)
    restaurant = StringField(required=True)
    prediction_inputs = DictField(required=True)
    estimated_time = FloatField(required=True)
    created_at = DateTimeField(default=timezone.now)

    meta = {"collection": "PredictionHistory", "ordering": ["-created_at"], "indexes": ["user_id", "created_at"]}
