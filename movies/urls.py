from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('like/<int:movie_id>/', views.toggle_like, name='toggle_like'),
    path('recommendations/', views.recommendations, name='recommendations'),
]
