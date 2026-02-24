from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Rohit Sharma is captain of MI</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>Surya kumar yadav is vice captain of MI</h1>')