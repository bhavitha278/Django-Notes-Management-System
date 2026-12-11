from django.urls import path
from . import views
urlpatterns = [
    
    path('city1/',views.city1),
    path('city2/',views.city2),
    path('city3/',views.city3),
    path('city4/',views.city4),
    path('city5/',views.city5)

]