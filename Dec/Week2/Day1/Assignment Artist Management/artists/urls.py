from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_artist),
    path('get/', views.get_artists),
    path('edit/<int:id>/', views.edit_artist),
    path('delete/<int:id>/', views.delete_artist),
]