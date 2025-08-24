from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Game(models.Model):
    title = models.CharField(max_length=100)
    genres = models.ManyToManyField(Genre , related_name="games")
    relise_year = models.IntegerField()
    rating = models.FloatField()


    def __str__(self):
        return f"{self.title} ({self.relise_year})"