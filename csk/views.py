from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
def captain(request):
    return HttpResponse("<h1>MS Dhoni is csk captain</h1>")

def vicecaptain(request):
    return HttpResponse('<h1> Suresh raina is VC of CSK and Mr.ipl</h1>')