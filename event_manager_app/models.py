from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Event(models.Model):
    
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True)
    title = models.CharField(max_length=10000)
    date_of_creation = models.DateField(auto_now_add=True)
    date_of_event = models.DateField()
    time_of_event = models.TimeField()
    description = models.TextField()
    host_name = models.CharField(max_length=100)


