# trip/forms.py
from django import forms
from .models import Tours, Expenses, Profile, Comment
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.utils.translation import gettext_lazy as _

class TourForm(forms.ModelForm):
    class Meta:
        model = Tours
        fields = [
            'title_uz', 'title_en', 'title_ru',
            'status', 'start_date', 'end_date',
            'description_uz', 'description_en', 'description_ru',
            'image'
        ]
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}),
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }


class ExpensesForm(forms.ModelForm):
    class Meta:
        model = Expenses
        fields = '__all__'
        widgets = {
            'added_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'comment_uz': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Izoh yozing...'}),
            'comment_en': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Izoh yozing...'}),
            'comment_ru': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Izoh yozing...'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'title_uz': forms.TextInput(attrs={'class': 'form-control'}),
            'title_en': forms.TextInput(attrs={'class': 'form-control'}),
            'title_ru': forms.TextInput(attrs={'class': 'form-control'}),
        }



class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

        labels = {
            'username': _('Foydalanuvchi nomi'),
            'email': _('Elektron pochta'),
            'password1': _('Parol'),
            'password2': _('Parolni tasdiqlash'),
        }

        error_messages = {
            'username': {
                'unique': _('Bu foydalanuvchi nomi allaqachon mavjud.'),
            }
        }


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['image', 'phone', 'bio']


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email',]

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Izoh yozing...'}),
        }
        