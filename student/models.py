from django.db import models

# Create your models here.:
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number=models.IntegerField()
    course = models.CharField(max_length=100)
    age=models.IntegerField()
    place = models.CharField(max_length=15)

    def __str__(self):
        return self.name