from django.contrib import admin
from . models import students
from . models import employee

# Register your models here.
admin.site.register(students)
admin.site.register(employee)