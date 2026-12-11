from django.urls import path
from . import views
urlpatterns = [
    
    path('home/',views.home),
    path('king/',views.trophy),
    path('ipl/',views.team),
    path('place/',views.city),
    path('vk/',views.jersey),
    path('home/',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('project/',views.project,name='project'),
    path('service/',views.service,name='service'),
    path('navbar/',views.navbar,name='navbar'),
    path('footer/',views.footer,name='footer'),
    path('add/',views.add,name='add'),
    path('multi/',views.multi,name='multi'),
    path('display/',views.display,name='display'),
    path('get_id/',views.get_id,name='get_id'),
    path('filter_id/',views.filter_id,name='filter_id'),
    path('update_id/',views.update_id,name='update_id'),
    path('delete_id/',views.delete_id,name='delete_id'),
    path('get_record/',views.get_record,name='get_record'),
    path('get_record/<int:aa>/',views.get_record,name='get_record'),
    path('multi/',views.multi,name='multi'),
    path('insert/',views.insert_record,name='insert'),
    path('update/<int:id>/',views.update_record,name='update'),
    path('delete/<int:id>/',views.delete_record,name='delete'),
]

