from django.urls import path
from .views import ArtistListAPIView

urlpatterns = [
    path('artists/', ArtistListAPIView.as_view(), name='artist-list'),
]