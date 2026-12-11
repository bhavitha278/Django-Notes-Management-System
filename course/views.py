from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def course1(request):
    return HttpResponse('python')

def course2(request):
    return HttpResponse('java')

def course3(request):
    return HttpResponse('html')

def course4(request):
    return HttpResponse('css')

def course5(request):
    return HttpResponse('ai')

