"""
Unit tests for dashboard application.
Run with: python manage.py test
"""
from django.test import TestCase, Client
from django.urls import reverse
from dashboard.utils import StudentDataManager


class StudentDataManagerTests(TestCase):
    """Test cases for StudentDataManager utility class."""
    
    def test_load_student_data(self):
        """Test loading student data from CSV."""
        students = StudentDataManager.load_student_data()
        self.assertIsNotNone(students)
        self.assertIsInstance(students, list)
        self.assertGreater(len(students), 0)
    
    def test_get_student_by_roll_no(self):
        """Test retrieving a specific student."""
        student = StudentDataManager.get_student_by_roll_no(1)
        self.assertIsNotNone(student)
        self.assertEqual(student['roll_no'], 1)
        self.assertIn('name', student)
        self.assertIn('attendance', student)
    
    def test_validate_roll_number(self):
        """Test roll number validation."""
        # Valid roll number
        self.assertTrue(StudentDataManager.validate_roll_number(1))
        
        # Invalid roll number
        self.assertFalse(StudentDataManager.validate_roll_number(99999))
    
    def test_calculate_statistics(self):
        """Test statistics calculation."""
        student = StudentDataManager.get_student_by_roll_no(1)
        if student:
            stats = StudentDataManager.calculate_statistics(student)
            
            self.assertIn('average_score', stats)
            self.assertIn('max_score', stats)
            self.assertIn('min_score', stats)
            self.assertIn('best_semester', stats)
            self.assertIn('worst_semester', stats)
            
            # Check ranges
            self.assertGreaterEqual(stats['average_score'], 0)
            self.assertLessEqual(stats['average_score'], 100)
            self.assertGreaterEqual(stats['best_semester'], 1)
            self.assertLessEqual(stats['best_semester'], 8)
    
    def test_get_performance_trend(self):
        """Test performance trend analysis."""
        student = StudentDataManager.get_student_by_roll_no(1)
        if student:
            trend = StudentDataManager.get_performance_trend(student)
            self.assertIn(trend, ['Improving', 'Declining', 'Stable'])


class ViewsTests(TestCase):
    """Test cases for dashboard views."""
    
    def setUp(self):
        """Set up test client."""
        self.client = Client()
    
    def test_landing_page_get(self):
        """Test landing page GET request."""
        response = self.client.get(reverse('landing'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard/landing.html')
    
    def test_landing_page_post_valid(self):
        """Test landing page POST with valid roll number."""
        response = self.client.post(reverse('landing'), {'roll_number': '1'})
        self.assertEqual(response.status_code, 302)  # Redirect
    
    def test_landing_page_post_invalid(self):
        """Test landing page POST with invalid roll number."""
        response = self.client.post(reverse('landing'), {'roll_number': '99999'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'not found')
    
    def test_dashboard_without_authentication(self):
        """Test dashboard access without authentication."""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to landing
    
    def test_dashboard_with_authentication(self):
        """Test dashboard access with authentication."""
        # Set session
        session = self.client.session
        session['roll_number'] = 1
        session.save()
        
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard/dashboard.html')
    
    def test_logout(self):
        """Test logout functionality."""
        # Set session
        session = self.client.session
        session['roll_number'] = 1
        session.save()
        
        # Logout
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)  # Redirect to landing
        
        # Check session is cleared
        self.assertNotIn('roll_number', self.client.session)
    
    def test_download_report(self):
        """Test CSV report download."""
        # Set session
        session = self.client.session
        session['roll_number'] = 1
        session.save()
        
        response = self.client.get(reverse('download_report'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'text/csv')
    
    def test_api_student_data(self):
        """Test API endpoint for student data."""
        # Set session
        session = self.client.session
        session['roll_number'] = 1
        session.save()
        
        response = self.client.get(reverse('api_student_data'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        
        # Check JSON structure
        data = response.json()
        self.assertIn('student', data)
        self.assertIn('statistics', data)
        self.assertIn('performance_trend', data)


class IntegrationTests(TestCase):
    """Integration tests for complete workflows."""
    
    def setUp(self):
        """Set up test client."""
        self.client = Client()
    
    def test_complete_user_flow(self):
        """Test complete user workflow from login to logout."""
        # Step 1: Access landing page
        response = self.client.get(reverse('landing'))
        self.assertEqual(response.status_code, 200)
        
        # Step 2: Submit roll number
        response = self.client.post(reverse('landing'), {'roll_number': '1'})
        self.assertEqual(response.status_code, 302)
        
        # Step 3: Access dashboard
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        
        # Step 4: Download report
        response = self.client.get(reverse('download_report'))
        self.assertEqual(response.status_code, 200)
        
        # Step 5: Logout
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)
        
        # Step 6: Verify can't access dashboard after logout
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)
