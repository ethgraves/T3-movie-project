from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['name', 'genre', 'imdb_rating', 'year', 'runtime']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Movie Title',}),

            'genre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Movie Genre',}),

            'imdb_rating': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Movie IMDB Rating',}),

            'year': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Movie Release Year',}),

            'runtime': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Movie Runtime',})}