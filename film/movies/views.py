from django.shortcuts import render
from django.http import HttpResponse, HttpRequest
from .models import Genre, Movie

# Create your views here.


def index(request: HttpRequest):
    genries=Genre.objects.all()
    movies=Movie.objects.all()
    context={
        "genries":genries,
        "movies":movies,
        "title":"Asosiy sahifa"
    }
    return render(request, template_name='movies/index.html', context=context)



def genre_by_movie(request, genre_id:int):
    genre=Genre.objects.get(id=genre_id)
    genries=Genre.objects.all()
    genres=Genre.objects.filter(id=genre_id)
    movies=Movie.objects.filter(genre_id=genre_id)
    context={
        "genres":genres,
        "movies":movies,
        "genries":genries,
        "title":genre.title,
    }
    return render(request, template_name="movies/index.html", context=context)



def movie_detail(request: HttpRequest, movie_id: int):
    movie = Movie.objects.get(id=movie_id)
    context = {
        "movie": movie,
        "title": movie.name,
    }
    return render(request, template_name="movies/detail.html", context=context)


