from django.db import models

# Create your models here.
class User(models.Model):
    gender_choice=[
        ('M', 'Male'),
        ('F', 'Female')    
    ]
    
    code = models.IntegerField()
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/')
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    gender = models.CharField(choices=gender_choice, max_length=100)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.name