from django.contrib import admin
from .models import Student

# Register your models here.
class AdminStudent(admin.ModelAdmin):
    list_display = ('name', 'email', 'course', 'age', 'created_at', 'updated_at')
    
admin.site.register(Student, AdminStudent)