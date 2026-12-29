from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your username...'
    }))  # <input type='text' class='form-control'>
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your password...'
    }))  # <input type='password'>

    class Meta:
        model = User


class RegistrationForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your username...'
    }))  # <input type='text' class='form-control'>
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your password...'
    }))  # <input type='password'>
    password2 = forms.CharField(label='Подтвердите Пароль', widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your password...'
    }))  # <input type='password'>
    email = forms.EmailField(label='Почта', widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Write your email...'
    }))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
