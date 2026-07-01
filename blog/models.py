from django.db import models

# Create your models here.
class Student(models.Model):
  name = models.CharField(max_length =100)
  
  math = models.FloatField()
  physics = models.FloatField()
  english = models.FloatField()
  biology = models.FloatField()

  def __str__ (self):
     return self.name