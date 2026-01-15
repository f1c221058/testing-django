from django.http  import HttpResponse
from django.shortcuts import render 
from employess.models import Employee

# def home(request):
#     employess= Employee.objects.all()
#
#     context = {
#         'employess' : employess,
#     } 
#     return render(request,'home.html',context) 

def home(request):
    # Perbaiki ejaan variabel di sini
    employees = Employee.objects.all() 

    context = {
        'employees': employees,} 
    return render(request, 'home.html', context)
