
from django.urls import path
from . import views

urlpatterns = [
   path('', views.students_list, name='students_list'),
   path('register/', views.register, name='register'),
   path('add/', views.add_students, name='add_students'),
   path('edit/<int:pk>/', views.edit_student, name='edit_student'),
   path('delete/<int:pk>/', views.delete_student, name='delete_student'),
   path('login/', views.Login, name='Login'),
   path('logout/', views.Logout, name='Logout'),
]