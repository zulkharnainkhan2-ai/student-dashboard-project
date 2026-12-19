"""
Django admin configuration for dashboard app.
"""
from django.contrib import admin

# If you create models in the future, register them here
# Example:
# from .models import Student
# admin.site.register(Student)

# Customize admin site headers
admin.site.site_header = "Student Portal Administration"
admin.site.site_title = "Student Portal Admin"
admin.site.index_title = "Welcome to Student Portal Admin"
