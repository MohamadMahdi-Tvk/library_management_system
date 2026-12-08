from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

MAX_PROFILE_IMAGE_SIZE = 5 * 1024 * 1024


class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'رمز عبور خود را وارد کنید',
            }
        )
    )

    password2 = forms.CharField(
        label='تکرار رمز عبور',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'رمز عبور را مجددا وارد کنید'
            }
        )
    )

    class Meta:
        model = User

        fields = [
            'username',
            'first_name',
            'last_name',
            # 'email',
            'phone_number',
            'address'
        ]

        labels = {
            'username': 'نام کاربری',
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            # 'email': 'ایمیل',
            'phone_number': 'شماره تلفن',
            'address': 'آدرس'
        }
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام کاربری خود را وارد کنید'
                }
            ),
            'first_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام خود را وارد کنید'
                }
            ),
            'last_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام خانوادگی خود را وارد کنید'
                }
            ),

            'phone_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'شماره تلفن خود را وارد کنید'
                }
            ),
            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'آدرس خود را وارد کنید',
                    'rows': 3,
                }
            )
        }


class UserInfoForm(forms.ModelForm):
    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'address',
            'profile_image',
        ]

        labels = {
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'email': 'ایمیل',
            'phone_number': 'شماره تلفن',
            'address': 'آدرس',
        }

        widgets = {

            'first_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام خود را وارد کنید'
                }
            ),

            'last_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام خانوادگی خود را وارد کنید'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'ایمیل خود را وارد کنید'
                }
            ),

            'phone_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'َشماره تلفن خود را وارد کنید'
                }
            ),

            'address': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'آدرس خود را وارد کنید',
                    'rows': 4
                }
            ),

            'profile_image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control', 'accept': 'image/*'
                }
            ),
        }

    def clean_profile_image(self):
        image = self.cleaned_data.get('profile_image')
        if image and image.size > MAX_PROFILE_IMAGE_SIZE:
            raise forms.ValidationError('حجم تصویر نباید بیشتر از 5 مگابایت باشد.')
        return image
