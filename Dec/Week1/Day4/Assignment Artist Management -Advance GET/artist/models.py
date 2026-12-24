from django.db import models

class Artist(models.Model):
    artist_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    category = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)
    hourly_rate = models.FloatField()
    experience = models.IntegerField()
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.artist_name
