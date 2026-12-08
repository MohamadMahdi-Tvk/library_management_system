from django import forms
from .models import Book, Author, Category

MAX_IMAGE_SIZE = 5 * 1024 * 1024


def validate_image_size(image):
    if image and image.size > MAX_IMAGE_SIZE:
        raise forms.ValidationError('حجم تصویر نباید بیشتر از 5 مگابایت باشد.')


class BookForm(forms.ModelForm):
    class Meta:
        model = Book

        fields = [
            'title',
            'author',
            'image',
            'categories',
            'isbn',
            'description',
            'publication_year',
            'pages',
            'quantity',
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'عنوان کتاب'
                }
            ),

            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control', 'accept': 'image/*'
                }
            ),

            'authors': forms.SelectMultiple(
                attrs={
                    'class': 'form-select',
                }
            ),

            'categories': forms.SelectMultiple(
                attrs={
                    'class': 'form-select',
                }
            ),

            'isbn': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'ISBN کتاب'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'توضیحات کتاب'
                }
            ),

            'publication_date': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'سال انتشار'
                }
            ),

            'pages': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'تعداد صفحات'
                }
            ),

            'quantity': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'تعداد نسخه‌ها'
                }
            ),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        validate_image_size(image)
        return image


class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author

        fields = [
            'full_name',
            'bio',
            'image',
        ]

        widgets = {
            'full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام و نام خانوادگی نویسنده'
                }
            ),

            'bio': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'زندگی نامه نویسنده'
                }
            ),

            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                    'accept': 'image/*'
                }
            ),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        validate_image_size(image)
        return image


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category

        fields = [
            'title',
            'description',
            'image',
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'نام دسته بندی'
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'توضیحات دسته بندی'
                }
            ),
            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control',
                    'accept': 'image/*'}
            ),
        }

    def clean_image(self):
        image = self.cleaned_data.get('image')
        validate_image_size(image)
        return image
