from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
from .models import Movie
from .forms import MovieForm

'''
Directs user to the Home Page (home_page.html)

The Home Page will allow the user to choose whether they want to:
	* Search/filter the list of movies
	* Add a movie
	* Edit a movie's information
'''
def home_page(request):
	print("--- [DEBUG_0] ---\nIn home_page()")
	return render(request, "home_page.html")


'''
Contains the list of movies, allow the user to
search, sort, and filter through the movies
'''
def movie_list(request):
	print("--- [DEBUG_1] ---\nIn movie_list()")

	page_number = request.GET.get("page", 1)
	name_query = request.GET.get("search_name", "").strip()
	genre_query = request.GET.get("search_genre", "").strip()
	imdb_rating_query = request.GET.get("search_imdb_rating", "").strip()
	year_query = request.GET.get("search_year", "").strip()
	runtime_query = request.GET.get("search_runtime", "").strip()
	budget_query = request.GET.get("search_budget", "").strip()
	box_office_gross_query = request.GET.get("search_box_office_gross", "").strip()

	sort_by = request.GET.get("sort_by", "name")	# Default

	# Handling descending order
	if sort_by == "name_descending":
		sort_by = "-name"
	elif sort_by == "imdb_rating_descending":
		sort_by = "-imdb_rating"
	elif sort_by == "year_descending":
		sort_by = "-year"
	elif sort_by == "runtime_descending":
		sort_by = "-runtime"

	movies = Movie.objects.all()

	if name_query or genre_query or imdb_rating_query or year_query or runtime_query or budget_query or box_office_gross_query:
		movies = movies.filter(
			name__icontains=name_query,
			genre__icontains=genre_query,
			imdb_rating__icontains=imdb_rating_query,
			year__icontains=year_query,
			runtime__icontains=runtime_query)

	movies = movies.order_by(sort_by)

	paginator = Paginator(movies, 10)
	page_obj = paginator.get_page(page_number)

	return render(request, "movie_list.html",
		{
			"movies": page_obj,
			"name_query": name_query,
			"genre_query": genre_query,
			"imdb_rating_query": imdb_rating_query,
			"year_query": year_query,
			"runtime_query": runtime_query,
			"sort_by": sort_by
		})


'''
Allows the user to add movies to the list
'''
def add_movie(request):
	print("--- [DEBUG_2] ---\nIn add_movie()")

	success = False
	added_movie = None

	if request.method == "POST":
		form = MovieForm(request.POST)

		if form.is_valid():
			new_movie = form.save()
			success = True
			added_movie = new_movie

			form = MovieForm()

			return render(request, "add_movie.html", 
				{
				"form": form,
				"added_movie": added_movie,
				"success": success
				})

	else:
		form = MovieForm()

	return render(request, "add_movie.html", 
				{
				"form": form,
				"added_movie": added_movie,
				"success": success
				})


'''
Allows the user to edit any movies already added to the list
'''
def edit_movie(request, movie_id):
	print("--- [DEBUG_3] ---\nIn edit_movie()")

	movie = get_object_or_404(Movie, id=movie_id)
	if request.method == "POST":
		form = MovieForm(request.POST, instance=movie)

		if form.is_valid():
			form.save()
			return redirect("movie_list")

	else:
		form = MovieForm(instance=movie)

	return render(request, "edit_movie.html",
		{
		"form": form,
		"movie": movie
		})


'''
Allows the user to delete any movies already added to the list
'''
def delete_movie(request, movie_id):
	print("--- [DEBUG_4] ---\nIn delete_movie()")

	movie = get_object_or_404(Movie, id=movie_id)

	movie.delete()
	return redirect("movie_list")

	return redirect("movie_list")