# """
# URL configuration for djangoproject project.

# The `urlpatterns` list routes URLs to views. For more information please see:
#     https://docs.djangoproject.com/en/5.2/topics/http/urls/
# Examples:
# Function views
#     1. Add an import:  from my_app import views
#     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# Class-based views
#     1. Add an import:  from other_app.views import Home
#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# Including another URLconf
#     1. Import the include() function: from django.urls import include, path
#     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# """
# from django.contrib import admin
# from django.urls import path, include

# from hello_world_app.views import hello
# from t2_hello_world.views import *
# from Database_Example.views import *
# from contacts.views import *


# urlpatterns = [
#     path('', include('hello_world_app.urls')),
#     path('', include('t2_hello_world.urls')),
#     path('', include('Database_Example.urls')),
#     path('contacts/', include('contacts.urls')),
    
# ]

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('hello/', include('hello_world_app.urls')),

    path('t2_hello/', include('t2_hello_world.urls')),
    
    path('score/', include('Database_Example.urls')),

    path('contacts/', include('contacts.urls')),

    path('movies/', include('movies.urls'))
]
    
