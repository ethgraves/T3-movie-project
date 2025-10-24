from django.urls import path
from t2_hello_world import views

urlpatterns = [
	path('t2_hello/', views.hello, name='hello_world'),
]