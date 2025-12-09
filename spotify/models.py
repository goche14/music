from django.db import models

class Artist(models.Model):
    name = models.CharField(max_length=200,blank=False)

    def __str__(self):
        return self.name


class Song(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    plays = models.PositiveIntegerField(max_length=200,blank=False)
    time = models.TimeField()

    def __str__(self):
        return self.title

class Album(models.Model):
    album = models.ForeignKey(Song, on_delete=models.CASCADE)
    realease = models.IntegerField()
    song_numbers = models.IntegerField()
    duration = models.TimeField()

    def __str__(self):
        return self.realease

