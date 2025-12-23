from django.shortcuts import render
from myApp.models import *

def HomePage(request):
    student_data=StudentModel.objects.all()
    teacher_data=TeacherModel.objects.all()
    product_data=ProductModel.objects.all()

    context={ 
        "students_data": student_data,
        "teachers_data": teacher_data,
        "products_data": product_data,

        }
    return render(request, "home.html", context)

def StudentPage(request):
    data=StudentModel.objects.all()
    data2=StudentModel.objects.filter(Age__gt=18)
    data3=StudentModel.objects.filter(Department="CSE")
    context={ "students":data,
              "students2":data2,
              "students3":data3,
             }
    return render(request, "student.html", context)

def TeacherPage(request):
    data=TeacherModel.objects.all()
    data2=TeacherModel.objects.filter(District="Chittagong")
    data3=TeacherModel.objects.filter(Salary__gt=50000)
    data4=TeacherModel.objects.filter(Subject="Mathematics")
    context={ "teachers":data,
              "teachers2":data2,
              "teachers3":data3,
              "teachers4":data4,
             }
    return render(request, "teacher.html", context)

def ProductPage(request):
    data=ProductModel.objects.all()
    data2=ProductModel.objects.filter(Price__gt=100)
    data3=ProductModel.objects.filter(Category="Electronics")
    data4=ProductModel.objects.filter(Stock__lt=10)
    context={ 
        "products":data,
        "products2":data2,
        "products3":data3,
        "products4":data4,

        }
    return render(request, "product.html", context)