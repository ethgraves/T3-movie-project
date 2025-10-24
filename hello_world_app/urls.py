from django.urls import path
from hello_world_app import views

urlpatterns = [
    path('hello_world_app/', views.hello, name='hello'),
    path('hello_world_app/index/', views.index, name='index'),
    path('hello_world_app/about/', views.about, name='about'),
    # path('example/', views.index, name='index'),
    # path('example/about/', views.about, name='about')
]