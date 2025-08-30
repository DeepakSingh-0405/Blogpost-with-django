from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name = 'blog_list'),
    path('blog_create/', views.blog_create, name = 'blog_create'),
    path('<int:blog_id>/blog_edit/', views.blog_edit, name = 'blog_edit'),
    path('<int:blog_id>/blog_delete/', views.blog_delete, name = 'blog_delete'),
    path('register/', views.register, name = 'register'),

]