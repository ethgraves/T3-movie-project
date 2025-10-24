from django import forms
from .models import Score

# ScoreForm is used to easily create or edit
# instances of the Score model in a form

class ScoreForm(forms.ModelForm):
	class Meta:
		model = Score
		fields = ['name', 'value']