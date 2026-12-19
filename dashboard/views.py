"""
Dashboard views for student portal.
Handles landing page, authentication, and dashboard display.
"""
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from .utils import StudentDataManager
import json


def landing_page(request):
    """
    Landing page with roll number input form.
    Validates roll number and redirects to dashboard.
    """
    if request.method == 'POST':
        try:
            roll_no = request.POST.get('roll_number', '').strip()
            
            # Validate input
            if not roll_no:
                messages.error(request, 'Please enter a roll number.')
                return render(request, 'dashboard/landing.html')
            
            # Convert to integer
            try:
                roll_no = int(roll_no)
            except ValueError:
                messages.error(request, 'Invalid roll number format. Please enter a valid number.')
                return render(request, 'dashboard/landing.html')
            
            # Validate roll number exists
            if not StudentDataManager.validate_roll_number(roll_no):
                messages.error(request, f'Roll number {roll_no} not found. Please check and try again.')
                return render(request, 'dashboard/landing.html')
            
            # Store roll number in session
            request.session['roll_number'] = roll_no
            
            # Redirect to dashboard
            return redirect('dashboard')
            
        except Exception as e:
            messages.error(request, f'An error occurred: {str(e)}')
            return render(request, 'dashboard/landing.html')
    
    # GET request - show landing page
    return render(request, 'dashboard/landing.html')


def dashboard(request):
    """
    Student dashboard page.
    Displays student information, statistics, and performance graph.
    """
    # Check if user has authenticated (roll number in session)
    roll_no = request.session.get('roll_number')
    
    if not roll_no:
        messages.warning(request, 'Please enter your roll number first.')
        return redirect('landing')
    
    try:
        # Get student data
        student = StudentDataManager.get_student_by_roll_no(roll_no)
        
        if not student:
            messages.error(request, 'Student data not found.')
            request.session.pop('roll_number', None)
            return redirect('landing')
        
        # Calculate statistics
        statistics = StudentDataManager.calculate_statistics(student)
        performance_trend = StudentDataManager.get_performance_trend(student)
        
        # Prepare semester data for graph
        semester_marks = StudentDataManager.get_semester_marks(student)
        semester_labels = [f'Sem {i+1}' for i in range(8)]
        
        # Context data for template
        context = {
            'student': student,
            'statistics': statistics,
            'performance_trend': performance_trend,
            'semester_labels': json.dumps(semester_labels),
            'semester_marks': json.dumps(semester_marks),
        }
        
        return render(request, 'dashboard/dashboard.html', context)
        
    except Exception as e:
        messages.error(request, f'Error loading dashboard: {str(e)}')
        return redirect('landing')


def logout_view(request):
    """
    Clear session and redirect to landing page.
    """
    request.session.flush()
    messages.success(request, 'Logged out successfully.')
    return redirect('landing')


@require_http_methods(["GET"])
def download_report(request):
    """
    Generate and download student report as CSV.
    """
    roll_no = request.session.get('roll_number')
    
    if not roll_no:
        return redirect('landing')
    
    try:
        student = StudentDataManager.get_student_by_roll_no(roll_no)
        
        if not student:
            return redirect('landing')
        
        statistics = StudentDataManager.calculate_statistics(student)
        
        # Create CSV response
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="student_report_{roll_no}.csv"'
        
        # Write CSV data
        import csv
        writer = csv.writer(response)
        
        # Header
        writer.writerow(['Student Report'])
        writer.writerow([])
        
        # Personal Information
        writer.writerow(['Personal Information'])
        writer.writerow(['Roll Number', student['roll_no']])
        writer.writerow(['Name', student['name']])
        writer.writerow(['Course', student['course']])
        writer.writerow(['Section', student['section']])
        writer.writerow(['Attendance', f"{student['attendance']}%"])
        writer.writerow(['Result', student['result']])
        writer.writerow([])
        
        # Semester Marks
        writer.writerow(['Semester Performance'])
        writer.writerow(['Semester', 'Marks'])
        for i in range(1, 9):
            writer.writerow([f'Semester {i}', student[f'sem{i}']])
        writer.writerow([])
        
        # Statistics
        writer.writerow(['Performance Statistics'])
        writer.writerow(['Average Score', statistics['average_score']])
        writer.writerow(['Highest Score', statistics['max_score']])
        writer.writerow(['Lowest Score', statistics['min_score']])
        writer.writerow(['Best Semester', f"Semester {statistics['best_semester']}"])
        writer.writerow(['Weakest Semester', f"Semester {statistics['worst_semester']}"])
        writer.writerow(['Passing Percentage', f"{statistics['passing_percentage']}%"])
        
        return response
        
    except Exception as e:
        messages.error(request, f'Error generating report: {str(e)}')
        return redirect('dashboard')


@require_http_methods(["GET"])
def api_student_data(request):
    """
    API endpoint to get student data as JSON.
    Useful for AJAX requests or external integrations.
    """
    roll_no = request.session.get('roll_number')
    
    if not roll_no:
        return JsonResponse({'error': 'Not authenticated'}, status=401)
    
    try:
        student = StudentDataManager.get_student_by_roll_no(roll_no)
        
        if not student:
            return JsonResponse({'error': 'Student not found'}, status=404)
        
        statistics = StudentDataManager.calculate_statistics(student)
        performance_trend = StudentDataManager.get_performance_trend(student)
        
        response_data = {
            'student': student,
            'statistics': statistics,
            'performance_trend': performance_trend
        }
        
        return JsonResponse(response_data)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
