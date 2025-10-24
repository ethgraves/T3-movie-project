from django.urls import path
from . import views

urlpatterns = [
	path('', views.score_view, name='score_view'), # path('[url_path]', [views].[function in views], name='[???]')

	path('edit/<int:score_id>/', views.edit_score, name='edit_score'),

	path('delete/<int:score_id>/', views.delete_score, name='delete_score'),

	
]