from mongoengine import BooleanField, DateTimeField, Document, EmailField, IntField, StringField
from django.utils import timezone


class UserProfileDocument(Document):
    django_user_id = IntField(required=True, unique=True)
    username = StringField(max_length=150)
    email = EmailField(required=True, unique=True)
    mobile = StringField(max_length=15)
    address = StringField()
    is_staff = BooleanField(default=False)
    created_at = DateTimeField(default=timezone.now)
    updated_at = DateTimeField(default=timezone.now)

    meta = {"collection": "Users", "indexes": ["email", "django_user_id"]}
