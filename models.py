from django.db import models

# Create your models here.
class question(models.Model):
    subject=models.CharField(max_length=20)
    question=models.CharField(max_length=200)
    answer=models.TextField()

    def _str_(self):
        return self.question