from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student
from .forms import StudentForm
from  django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .forms import RegistrationForm
from django.contrib import auth

# Create your views here.
def students_list(request):
    query = request.GET.get('q')
    student = Student.objects.all().order_by('id')

    if query:
        student = student.filter(name__icontains=query)

    paginator = Paginator(student, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)


    context = {
        'students': student,
        'page_obj': page_obj
    }
    return render(request, "students_list.html", context)

def add_students(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
           form.save()
           messages.success(request, "Student added successfully!")
           return redirect('students_list')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form':form})   
 
def edit_student(request, pk):
    student = Student.objects.get(pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "student updated successfully!")
            return redirect('students_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'add_student.html', {'form':form})     

def delete_student(request, pk):
    student = Student.objects.get(pk=pk)
    student.delete()
    messages.success(request, "student deleted successfully!")
    return redirect('students_list')   
        
def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Login')
        else:
            print(form.errors)
    else:
        form = RegistrationForm()
    context = {
        'form': form
    }
    return render(request, "register.html", context) 

def Login(request): 
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = auth.authenticate(username=username, password=password)
            if user is not None:
                auth.login(request, user)
                return redirect('add_students')
    else:
        form = AuthenticationForm()

    context = { 
        'form' : form
    }    
    return render(request, 'login.html', context)  

def Logout(request):
    auth.logout(request)
    return redirect('student_list')


