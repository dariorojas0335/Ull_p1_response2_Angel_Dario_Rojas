from django.shortcuts import render, HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse('<h1>Hola Ángel Darío Rojas grupo 5ºJ</h1>')