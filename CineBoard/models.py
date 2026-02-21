from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Rating(models.Model):
    score = models.IntegerField()

    def __str__(self):
        return str(self.score)


class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    release_date = models.DateField()
    rating = models.ForeignKey(Rating, on_delete=models.SET_NULL, null=True)
    tags = models.ManyToManyField(Tag)

    def get_absolute_url(self):
        return reverse('movie_list')

    def __str__(self):
        return self.title


class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def get_absolute_url(self):
        return reverse('movie_detail', kwargs={'pk': self.movie.pk})

    def __str__(self):
        return f"{self.user} - {self.movie}"