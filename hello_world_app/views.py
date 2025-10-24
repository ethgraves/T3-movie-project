from django.shortcuts import render
from django.http import HttpResponse

# def hello(request):
#     return HttpResponse("Hello, world!")

def hello(request):
    return render(request, 'base_hello.html')

def index(request):
    return render(request, 'index_hello.html')

def about(request):
    return render(request, 'about_hello.html')