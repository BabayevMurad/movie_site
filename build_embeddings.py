import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "movie_site.settings")
django.setup()

import json
import numpy as np
from sentence_transformers import SentenceTransformer
from movies.models import Movie, MovieEmbedding

def generate_embeddings():
    print("Loading AI model...")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    movies = Movie.objects.all()

    for movie in movies:
        text = movie.title + " " + movie.description
        vector = model.encode([text])[0]   # 384-dim vector

        vector_json = json.dumps(vector.tolist())

        emb, created = MovieEmbedding.objects.get_or_create(movie=movie)
        emb.vector_json = vector_json
        emb.save()

        print(f"Embedding saved → {movie.title}")

    print("✔ Embedding generation complete!")

