from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from accounts.models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "mobile", "is_staff", "is_active")
    search_fields = ("username", "email", "mobile")
    fieldsets = UserAdmin.fieldsets + (
        ("Profile", {"fields": ("mobile", "address", "profile_picture")}),
    )
