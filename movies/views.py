from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
from .recommender import recommend_movies_ml


def movie_list(request):
    movies = Movie.objects.all()

    liked_ids = request.session.get("liked_movies", [])
    liked_set = set(liked_ids)

    for movie in movies:
        movie.is_liked = movie.id in liked_set

    return render(request, "movies/movie_list.html", {
        "movies": movies
    })


def toggle_like(request, movie_id):
    if request.method != "POST":
        return redirect("movie_list")

    liked = request.session.get("liked_movies", [])

    if movie_id in liked:
        liked.remove(movie_id)
    else:
        liked.append(movie_id)

    request.session["liked_movies"] = liked

    return redirect(request.META.get("HTTP_REFERER", "movie_list"))


def recommendations(request):
    liked_ids = request.session.get("liked_movies", [])

    recommended = recommend_movies_ml(liked_ids)

    liked_set = set(liked_ids)
    for movie in recommended:
        movie.is_liked = movie.id in liked_set

    return render(request, "movies/recommendations.html", {
        "recommended_movies": recommended,
        "message": None
    })
