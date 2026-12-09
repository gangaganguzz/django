from django.shortcuts import render
from .models import Movie


def add_movie(request):
    message = ""

    if request.method == "POST":
        name = request.POST.get('name')
        year = request.POST.get('release_year')

        movie = Movie(name=name, release_year=year)
        movie.save()

        message = f"Movie saved: {name} ({year})"

    return render(request, 'movies/movie_form.html', {'message': message})