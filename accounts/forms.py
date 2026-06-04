from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import User

class RegisterForm(UserCreationForm):
    phone_number = forms.CharField(
        max_length=15,
        required=False,
        label='شماره موبایل',
        widget=forms.TextInput(attrs={
            'class': 'input',
            'placeholder': 'شماره موبایل (اختیاری)'
        })
    )
    email = forms.EmailField(
        required=True,
        label='آدرس ایمیل',
        widget=forms.EmailInput(attrs={
            'class': 'input',
            'placeholder': 'example@domain.com'
        })
    )
    # اضافه کردن کلاس input به فیلدهای رمز عبور
    password1 = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput(attrs={
            'class': 'input',
            'placeholder': 'رمز عبور'
        })
    )
    password2 = forms.CharField(
        label='تکرار رمز عبور',
        widget=forms.PasswordInput(attrs={
            'class': 'input',
            'placeholder': 'تکرار رمز عبور'
        })
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'phone_number', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'input',
                'placeholder': 'نام کاربری'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('این ایمیل قبلاً ثبت شده است.')
        return email