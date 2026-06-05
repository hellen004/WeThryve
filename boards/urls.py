from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('create/', views.create_board, name='create'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
]