from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from core import views

urlpatterns = [
    path('register/', views.register),
    path('login/', LoginView.as_view(template_name='auth.html')),
    path('logout/', LogoutView.as_view()),
    path('', views.home),
    path('board/<int:pk>/', views.home),
]
