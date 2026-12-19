"""
Dashboard models.

Note: This application uses CSV data instead of database models.
If you need to migrate to database storage in the future, 
you can define Student model here.
"""
from django.db import models

# Example Student model (not currently used - using CSV instead)
# Uncomment and migrate if you want to use database storage

# class Student(models.Model):
#     roll_no = models.IntegerField(unique=True, primary_key=True)
#     name = models.CharField(max_length=200)
#     course = models.CharField(max_length=100)
#     section = models.CharField(max_length=10)
#     sem1 = models.IntegerField()
#     sem2 = models.IntegerField()
#     sem3 = models.IntegerField()
#     sem4 = models.IntegerField()
#     sem5 = models.IntegerField()
#     sem6 = models.IntegerField()
#     sem7 = models.IntegerField()
#     sem8 = models.IntegerField()
#     attendance = models.FloatField()
#     result = models.CharField(max_length=10)
#     
#     class Meta:
#         ordering = ['roll_no']
#     
#     def __str__(self):
#         return f"{self.roll_no} - {self.name}"
