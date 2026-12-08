from django.db import transaction
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver

from .models import Author, Book, Category


IMAGE_MODELS = (Author, Book, Category)


def _capture_old_image(sender, instance):
    if not instance.pk:
        instance._old_image_name = None
        return

    try:
        old_instance = sender.objects.get(pk=instance.pk)
    except sender.DoesNotExist:
        instance._old_image_name = None
        return

    old_image = getattr(old_instance, 'image', None)
    instance._old_image_name = old_image.name if old_image else None


@receiver(pre_save, sender=Author)
def author_pre_save(sender, instance, **kwargs):
    _capture_old_image(sender, instance)


@receiver(pre_save, sender=Category)
def category_pre_save(sender, instance, **kwargs):
    _capture_old_image(sender, instance)


@receiver(pre_save, sender=Book)
def book_pre_save(sender, instance, **kwargs):
    _capture_old_image(sender, instance)


def _delete_old_image(instance):
    old_name = getattr(instance, '_old_image_name', None)
    new_name = instance.image.name if instance.image else None

    if old_name and old_name != new_name:
        def delete_file():
            instance.image.storage.delete(old_name)

        transaction.on_commit(delete_file)


@receiver(post_save, sender=Author)
def author_post_save(sender, instance, **kwargs):
    _delete_old_image(instance)


@receiver(post_save, sender=Category)
def category_post_save(sender, instance, **kwargs):
    _delete_old_image(instance)


@receiver(post_save, sender=Book)
def book_post_save(sender, instance, **kwargs):
    _delete_old_image(instance)


@receiver(post_delete, sender=Author)
def author_post_delete(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)


@receiver(post_delete, sender=Category)
def category_post_delete(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)


@receiver(post_delete, sender=Book)
def book_post_delete(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)
