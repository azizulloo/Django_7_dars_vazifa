from django.urls import path
from .views import index, genre_by_movie, movie_detail

urlpatterns = [
    path('', index, name='home'),
    path('genre/<int:genre_id>/', genre_by_movie, name='genre_by_movie'),
    path('movie/<int:movie_id>/', movie_detail, name='detail'),
]