import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from movies.models import Movie, MovieEmbedding

def recommend_movies_ml(liked_ids, top_n=20):
    if not liked_ids:
        return []

    liked_vectors = []
    for movie_id in liked_ids:
        try:
            emb = MovieEmbedding.objects.get(movie_id=movie_id)
            liked_vectors.append(emb.get_vector())
        except MovieEmbedding.DoesNotExist:
            continue

    if not liked_vectors:
        return []

    user_vector = np.mean(liked_vectors, axis=0).reshape(1, -1)

    all_movies = Movie.objects.all()

    scored = []

    for movie in all_movies:
        if movie.id in liked_ids:
            continue

        try:
            emb = MovieEmbedding.objects.get(movie=movie)
        except MovieEmbedding.DoesNotExist:
            continue

        sim = cosine_similarity(user_vector, emb.get_vector().reshape(1, -1))[0][0]

        scored.append((sim, movie))

    # Sort by ML similarity score
    scored.sort(key=lambda x: x[0], reverse=True)

    recommended = [movie for _, movie in scored[:top_n]]

    return recommended
