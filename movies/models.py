from django.db import models
import numpy as np
import json

class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image_url = models.URLField()

    def __str__(self):
        return self.title


class MovieEmbedding(models.Model):
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE, related_name="embedding")
    vector_json = models.TextField()  # Embedding JSON formatda saxlanır

    def get_vector(self):
        return np.array(json.loads(self.vector_json))
