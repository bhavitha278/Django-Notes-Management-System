from django.urls import path
from . import views
urlpatterns = [
    
    path('season1/',views.season1),
    path('season2/',views.season2),
    path('season3/',views.season3),
    path('season4/',views.season4),
    path('season5/',views.season5)

]