from django.urls import path

from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout,name='logout'),
    path('profile/', views.profile, name='profile'),
    path('address/add/', views.add_address, name='add_address'),
    path('address/<int:id>/edit/', views.edit_address, name='edit_address'),
    path('address/<int:id>/delete/', views.delete_address,name='delete_address'),
    ]