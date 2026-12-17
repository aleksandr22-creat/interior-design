from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Order


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name']
        labels = {
            'username': 'Логин',
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['category', 'title', 'description']
        labels = {
            'category': 'Категория помещения',
            'title': 'Название помещения',
            'description': 'Описание (что нужно сделать)',
        }
