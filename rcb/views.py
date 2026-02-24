from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>Virat Kohli is captain of RCB</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>Rajat Patidar is vice captain of RCB</h1>')