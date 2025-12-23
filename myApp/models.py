from django.db import models

class StudentModel(models.Model):
    Name=models.CharField(max_length=100)
    Age=models.IntegerField()
    Department=models.CharField(max_length=50)
    Email=models.EmailField(unique=True)
    Gpa=models.DecimalField(max_digits=4,decimal_places=2)
    AdmissionDate=models.DateField()

class TeacherModel(models.Model):
    Name=models.CharField(max_length=100)
    Subject=models.CharField(max_length=100)
    District=models.CharField(max_length=100)
    Salary=models.DecimalField(max_digits=10,decimal_places=2)
    JoiningDate=models.DateField()
    Email=models.EmailField(unique=True)

class ProductModel(models.Model):
    Name=models.CharField(max_length=100)
    Price=models.DecimalField(max_digits=10,decimal_places=2)
    Category=models.CharField(max_length=50)
    Stock=models.IntegerField()
    Brand=models.CharField(max_length=100)
    AddedDate=models.DateTimeField()

