from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=10,blank=True, null=True)
    password = models.CharField(max_length=100,blank=True, null=True)
    search = models.CharField(max_length=100, blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    datetime = models.DateTimeField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    QUALIFICATION_CHOICES = [
        ('btech', 'BTech'),
        ('bca', 'BCA'),
        ('bcom', 'BCom'),
    ]
    qualification = models.CharField(max_length=10,choices=QUALIFICATION_CHOICES, blank=True,null=True)
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]
    gender = models.CharField(max_length=10,choices=GENDER_CHOICES,blank=True,null=True)
    file = models.FileField(upload_to='files/', blank=True, null=True)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    








    # def __str__(self):
    #     # return self.name + ' '+ self.email + ' ' + self.
    #     return str(self.contact)