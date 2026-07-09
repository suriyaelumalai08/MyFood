from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone

from accounts.models import User
from accounts.mongo_documents import UserProfileDocument


@receiver(post_save, sender=User)
def mirror_user_to_mongo(sender, instance, **kwargs):
    UserProfileDocument.objects(django_user_id=instance.id).modify(
        upsert=True,
        new=True,
        set__username=instance.username,
        set__email=instance.email,
        set__mobile=instance.mobile,
        set__address=instance.address,
        set__is_staff=instance.is_staff,
        set__updated_at=timezone.now(),
        set_on_insert__created_at=timezone.now(),
    )


@receiver(post_delete, sender=User)
def delete_mongo_user(sender, instance, **kwargs):
    UserProfileDocument.objects(django_user_id=instance.id).delete()
