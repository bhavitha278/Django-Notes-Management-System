from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def science(request):
    return HttpResponse('data science')

def  cyber(request):
    return HttpResponse('cyber security')

def  hardware(request):
    return HttpResponse('ece,eee')

def  software(request):
    return HttpResponse('cse')

def ai(request):
    return HttpResponse('aiml')


