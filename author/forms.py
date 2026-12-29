from django import forms
from django.contrib.auth import get_user_model
from .models import CaptchaModel

User = get_user_model()


class RegisterForm(forms.Form):
    username = forms.CharField(label='Username', max_length=50, min_length=2,
                               error_messages={'required': 'Please enter your username',
                                               'max_length': '用户长度在2-50之间',
                                               'min_length': '用户长度在2-50之间'})
    email = forms.EmailField(error_messages={'required': 'Please enter your email', 'invalid': '请传入一个正确的邮箱'})
    captcha = forms.CharField(max_length=4, min_length=4, error_messages={'required': 'Please enter your captcha',
                                                                          'max_length': '请输入4位验证码',
                                                                          'min_length': '请输入4位验证码'})
    password = forms.CharField(max_length=20, min_length=6, error_messages={'required': 'Please enter your password',
                                                                            'max_length': '用户长度在6-20之间',
                                                                            'min_length': '用户长度在6-20之间'})

    def clean_email(self):
        email = self.cleaned_data['email']
        exists = User.objects.filter(email=email).exists()
        if exists:
            raise forms.ValidationError('Email already registered')
        return email

    def clean_captcha(self):
        captcha = self.cleaned_data.get('captcha')
        email = self.cleaned_data.get('email')
        if not email:
            return captcha
        captcha_model = CaptchaModel.objects.filter(email=email, captcha=captcha).first()
        if not captcha_model:
            raise forms.ValidationError('Captcha not found')
        captcha_model.delete()
        return captcha


class LoginForm(forms.Form):
    email = forms.EmailField(error_messages={'required': 'Please enter your email', 'invalid': '请传入一个正确的邮箱'})
    password = forms.CharField(max_length=20, min_length=6, error_messages={'required': 'Please enter your password',})
    remember = forms.IntegerField(required=False)
