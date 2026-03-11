from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    title = models.CharField(max_length=200)
    year = models.PositiveIntegerField(null=True, blank=True)
    genre = models.CharField(max_length=100, blank=True)
    duration = models.CharField(max_length=50, blank=True)
    director = models.CharField(max_length=200, blank=True)
    poster = models.URLField(max_length=5000, blank=True)   # ← FIXED (only this line changed)
    short = models.CharField(max_length=255, blank=True)
    synopsis = models.TextField(blank=True)

    def avg_rating(self):           
        qs = self.reviews.all()
        if not qs.exists(): return None
        return round(sum(r.rating for r in qs) / qs.count(), 1)

    def review_count(self):
        return self.reviews.count()

    def __str__(self):
        return self.title


class Review(models.Model):
    movie = models.ForeignKey(Movie, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField()
    text = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return f'Review {self.rating} by {self.user} on {self.movie}'




