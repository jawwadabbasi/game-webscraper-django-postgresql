from django.urls import path
from .api_views import games_list, game_detail

urlpatterns = [
    path("games/", games_list),
    path("games/<int:pk>/", game_detail),
]