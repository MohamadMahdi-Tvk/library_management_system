from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime
import os


def profile_image_upload_path(instance, filename):
    extension = os.path.splitext(filename)[1]
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    username = instance.username
    new_filename = f'{username}_{timestamp}{extension}'

    return f'users/profile/{new_filename}'


class User(AbstractUser):
    phone_number = models.CharField(max_length=11, verbose_name='شماره تلفن')
    address = models.TextField(blank=True, verbose_name='آدرس')
    profile_image = models.ImageField(
        upload_to=profile_image_upload_path,
        blank=True,
        null=True,
        verbose_name='عکس پروفایل')

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'users'
        verbose_name = 'کاربر'
        verbose_name_plural = 'کاربران'
