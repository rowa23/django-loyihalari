from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def funksiya1(request):
    return HttpResponse("Bu app2 dagi funksiya1")

def funksiya2(request):
    return HttpResponse("Bu app2 dagi funksiya2")

def funksiya3(request):
    return HttpResponse("Bu app2 dagi funksiya3")

