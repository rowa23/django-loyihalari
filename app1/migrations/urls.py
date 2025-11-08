from django.urls import path
from app1 import views


urlpatterns = [
    path('fun1/', views.funksiya1),
    path('fun2/', views.funksiya2),
    path('fun3/', views.funksiya3),
]
