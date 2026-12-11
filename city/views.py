from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def city1(request):
    return HttpResponse('Bangalore.....')

def city2(request):
    return HttpResponse('Hyderabad.....')

def city3(request):
    return HttpResponse('Chennai.....')

def city4(request):
    return HttpResponse('Kerala.....')

def city5(request):
    return HttpResponse('Vizag.....')


