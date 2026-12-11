from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def season1(request):
    return HttpResponse('Rainy')

def season2(request):
    return HttpResponse('Summer')

def season3(request):
    return HttpResponse('Winter')

def season4(request):
    return HttpResponse('Spring')

def season5(request):
    return HttpResponse('Autumn')


