from django.db import models

# Create your models here.

class Genre(models.Model):
    title=models.CharField(max_length=255)
    description=models.TextField(null=True, blank=True)
    
    def __str__(self):
        return self.title
    
    
    
class Movie(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(null=True, blank=True)
    image=models.ImageField(upload_to="images/", null=True, blank=True)
    video=models.FileField(upload_to="videos/", null=True, blank=True)
    created=models.DateTimeField(auto_now_add=True)
    updated=models.DateTimeField(auto_now=True)
    published=models.BooleanField(default=True)
    views=models.IntegerField(default=0)

    genre=models.ForeignKey(Genre, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
