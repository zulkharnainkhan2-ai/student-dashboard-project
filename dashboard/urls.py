"""
URL configuration for dashboard app.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('download-report/', views.download_report, name='download_report'),
    path('api/student-data/', views.api_student_data, name='api_student_data'),
]
