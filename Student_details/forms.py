from django import forms
from .models import Student
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'course', 'age']

        widgets = {
            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Full name'
                }
            ),

            'email': forms.EmailInput(
                 attrs={
                     'class': 'form-control',
                     'placeholder':'Enter Email'
                 }
            ),
            
            'course': forms.TextInput(
                 attrs={
                     'class': 'form-control',
                     'placeholder':'Enter Course'
                 }
            ),

            'age': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter Age',
                    'min': '10'
                }
            )
        }

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User     
        fields = ('username', 'password1', 'password2')