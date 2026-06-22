from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
import re


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Номер телефона (только цифры)',
            'maxlength': '15'
        }),
        label='Номер телефона',
        help_text='Введите номер телефона только цифрами, например: 79001234567'
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Пароль'
        }),
        label='Пароль'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Повторите пароль'
        }),
        label='Подтверждение пароля'
    )

    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^\d+$', username):
            raise forms.ValidationError('Номер телефона должен содержать только цифры')
        if len(username) < 10:
            raise forms.ValidationError('Номер телефона слишком короткий')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Пользователь с таким номером уже зарегистрирован')
        return username


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Номер телефона'
        }),
        label='Номер телефона'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Пароль'
        }),
        label='Пароль'
    )