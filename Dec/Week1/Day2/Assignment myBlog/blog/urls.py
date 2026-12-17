from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blogs/', views.blog_list, name='blogs'),
    path('blogs/<int:blog_id>/', views.blog_details, name='blog_details'),
]