from django.db import models

# Create your models here.
class youtube(models.Model):
    title=models.TextField()
    image=models.FileField(upload_to='image/')
    video=models.FileField(upload_to='video/')
    audio=models.FileField(upload_to='audio/')