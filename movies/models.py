from django.db import models

class Movie(models.Model):
	# Specifications for each movie
	name = models.CharField(max_length=150)
	genre = models.CharField(max_length=100)
	imdb_rating = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
	year = models.IntegerField()
	runtime = models.IntegerField()

	def __str__(self):
		return self.name