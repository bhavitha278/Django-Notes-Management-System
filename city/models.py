from django.db import models

# Create your models here.
class students(models.Model):
    stu_id=models.IntegerField()
    name=models.CharField(max_length=100)
    email=models.EmailField()
    phone_nu=models.IntegerField()
    dept=models.CharField()



class employee(models.Model):
    emp_id=models.IntegerField()
    name=models.CharField(max_length=100)
    email=models.EmailField()
    salary=models.IntegerField()

    def __str__(self):
        return self.name

