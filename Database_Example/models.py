from django.db import models

class Score(models.Model):	# Each instance is a new data entry in the "Score" table
							# "name" is one column, and "value" is another column
							# Each instance is a new row
	name = models.CharField(max_length = 100)	# CharField (for text)
	value = models.IntegerField()				# IntegerField (for integers)

	def __str__(self):
		return self.name