from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie
import re

STOP_WORDS = {
    'the', 'a', 'an', 'and', 'of', 'to', 'is', 'in', 'on', 'for', 'with',
    'at', 'by', 'from', 'as', 'this', 'that', 'it', 'its', 'be'
}

def _tokenize(text: str):
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', ' ', text)
    words = [
        w for w in text.split()
        if w and w not in STOP_WORDS
    ]
    return set(words)


def movie_list(request):
    movies = Movie.objects.all()

    liked_ids = request.session.get('liked_movies', [])
    liked_ids_set = set(liked_ids)

    # Hər obyektə dinamik field əlavə edirik
    for m in movies:
        m.is_liked = m.id in liked_ids_set

    return render(request, 'movies/movie_list.html', {
        'movies': movies,
    })


def toggle_like(request, movie_id):
    if request.method != 'POST':
        return redirect('movie_list')

    movie = get_object_or_404(Movie, id=movie_id)

    liked_ids = request.session.get('liked_movies', [])

    if movie.id in liked_ids:
        liked_ids.remove(movie.id)
    else:
        liked_ids.append(movie.id)

    request.session['liked_movies'] = liked_ids

    return redirect('movie_list')


def recommendations(request):
    liked_ids = request.session.get('liked_movies', [])
    if not liked_ids:
        return render(request, 'movies/recommendations.html', {
            'recommended_movies': [],
            'message': 'Hələ heç bir film like etməmisən. Öncə filmləri like et.'
        })

    liked_ids_set = set(liked_ids)

    liked_movies = Movie.objects.filter(id__in=liked_ids)
    candidate_movies = Movie.objects.exclude(id__in=liked_ids)

    liked_keywords = set()
    for movie in liked_movies:
        liked_keywords |= _tokenize(movie.title + ' ' + movie.description)

    scored = []
    for movie in candidate_movies:
        movie_keywords = _tokenize(movie.title + ' ' + movie.description)
        score = len(liked_keywords & movie_keywords)
        if score > 0:
            scored.append((score, movie))

    scored.sort(key=lambda x: x[0], reverse=True)

    recommended_movies = [m for _, m in scored][:20]

    if not recommended_movies:
        recommended_movies = list(candidate_movies[:20])

    for m in recommended_movies:
        m.is_liked = m.id in liked_ids_set

    return render(request, 'movies/recommendations.html', {
        'recommended_movies': recommended_movies,
        'message': None,
    })
