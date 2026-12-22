from django.urls import path
from .views import artist_api

urlpatterns = [
    path('artists/', artist_api, name='artist_api'),
]