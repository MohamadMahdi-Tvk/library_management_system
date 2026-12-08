from django.db import transaction
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver
from .models import User


@receiver(pre_save, sender=User)
def user_pre_save(sender, instance, **kwargs):
    if not instance.pk:
        instance._old_profile_image_name = None
        return

    try:
        old_user = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        instance._old_profile_image_name = None
        return

    instance._old_profile_image_name = (
        old_user.profile_image.name if old_user.profile_image else None
    )


@receiver(post_save, sender=User)
def user_post_save(sender, instance, **kwargs):
    old_name = getattr(instance, '_old_profile_image_name', None)
    new_name = instance.profile_image.name if instance.profile_image else None

    if old_name and old_name != new_name:
        transaction.on_commit(
            lambda: instance.profile_image.storage.delete(old_name)
        )


@receiver(post_delete, sender=User)
def user_post_delete(sender, instance, **kwargs):
    if instance.profile_image:
        instance.profile_image.delete(save=False)
