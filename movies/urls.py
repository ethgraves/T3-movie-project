from django.urls import path
from . import views

urlpatterns = [
	path("", views.home_page, name="home_page"),

	path("movie_list/", views.movie_list, name="movie_list"),

	path("add/", views.add_movie, name="add_movie"),

	path("edit/<int:movie_id>/", views.edit_movie, name="edit_movie"),

	path("delete/<int:movie_id>/", views.delete_movie, name="delete_movie")
]