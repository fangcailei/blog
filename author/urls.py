from django.urls import path
from . import views
app_name = 'author'
urlpatterns = [
    path('login', views.grlogin, name='login'),
    path('register', views.register, name='register'),
    path('captcha', views.send_email_captcha, name='captcha'),
    path('logout', views.tuichu, name='logout'),
]