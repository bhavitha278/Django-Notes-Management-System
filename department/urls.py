from django.urls import path
from . import views
urlpatterns = [
    
    path('science/',views.science),
    path('cyber/',views.cyber),
    path('hardware/',views.hardware),
    path('software/',views.software),
    path('ai/',views.ai)

]