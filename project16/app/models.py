from django.db import models

# Create your models here.
class Country(models.Model):
    Country_id=models.IntegerField(primary_key=True)
    Country_name=models.CharField(max_length=100,unique=True)

class Capital(models.Model):
    Capital_id=models.IntegerField(primary_key=True)
    Capital_name=models.CharField(max_length=100,unique=True)
    country=models.OneToOneField(Country,on_delete=models.CASCADE)