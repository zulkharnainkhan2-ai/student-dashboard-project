"""
Utility functions for handling student data from CSV.
Includes caching, data validation, and analysis functions.
"""
import csv
import os
from django.conf import settings
from django.core.cache import cache
from typing import Dict, List, Optional


class StudentDataManager:
    """Manager class for handling student data operations."""
    
    CACHE_KEY = 'student_data_cache'
    CACHE_TIMEOUT = 3600  # 1 hour
    
    @staticmethod
    def load_student_data() -> List[Dict]:
        """
        Load student data from CSV file with caching.
        Returns a list of dictionaries containing student information.
        """
        # Try to get from cache first
        cached_data = cache.get(StudentDataManager.CACHE_KEY)
        if cached_data is not None:
            return cached_data
        
        # Load from CSV if not cached
        csv_path = settings.CSV_DATA_PATH
        
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"CSV file not found at: {csv_path}")
        
        students = []
        
        try:
            with open(csv_path, 'r', encoding='utf-8') as file:
                csv_reader = csv.DictReader(file)
                
                for row in csv_reader:
                    # Clean and convert data types
                    student = {
                        'roll_no': int(row['Roll.no']),
                        'name': row['Name'].strip(),
                        'course': row['Course'].strip(),
                        'section': row['Section'].strip(),
                        'sem1': int(row['SEM-1']),
                        'sem2': int(row['SEM-2']),
                        'sem3': int(row['SEM-3']),
                        'sem4': int(row['SEM-4']),
                        'sem5': int(row['SEM-5']),
                        'sem6': int(row['SEM-6']),
                        'sem7': int(row['SEM-7']),
                        'sem8': int(row['SEM-8']),
                        'attendance': float(row['Attendance (%)']),
                        'result': row['Result'].strip()
                    }
                    students.append(student)
            
            # Cache the loaded data
            cache.set(StudentDataManager.CACHE_KEY, students, StudentDataManager.CACHE_TIMEOUT)
            
            return students
            
        except Exception as e:
            raise Exception(f"Error loading CSV data: {str(e)}")
    
    @staticmethod
    def get_student_by_roll_no(roll_no: int) -> Optional[Dict]:
        """
        Retrieve a specific student by roll number.
        Returns None if student not found.
        """
        students = StudentDataManager.load_student_data()
        
        for student in students:
            if student['roll_no'] == roll_no:
                return student
        
        return None
    
    @staticmethod
    def validate_roll_number(roll_no: int) -> bool:
        """
        Check if a roll number exists in the database.
        """
        return StudentDataManager.get_student_by_roll_no(roll_no) is not None
    
    @staticmethod
    def get_semester_marks(student: Dict) -> List[int]:
        """
        Extract semester marks as a list.
        """
        return [
            student['sem1'], student['sem2'], student['sem3'], student['sem4'],
            student['sem5'], student['sem6'], student['sem7'], student['sem8']
        ]
    
    @staticmethod
    def calculate_statistics(student: Dict) -> Dict:
        """
        Calculate various statistics for a student.
        Returns a dictionary with average, best, worst semester info.
        """
        semester_marks = StudentDataManager.get_semester_marks(student)
        
        # Calculate statistics
        average_score = sum(semester_marks) / len(semester_marks)
        max_score = max(semester_marks)
        min_score = min(semester_marks)
        
        # Find best and worst semesters
        best_semester = semester_marks.index(max_score) + 1
        worst_semester = semester_marks.index(min_score) + 1
        
        # Calculate passing percentage (assuming 40 is passing)
        passing_marks = [score for score in semester_marks if score >= 40]
        passing_percentage = (len(passing_marks) / len(semester_marks)) * 100
        
        return {
            'average_score': round(average_score, 2),
            'max_score': max_score,
            'min_score': min_score,
            'best_semester': best_semester,
            'worst_semester': worst_semester,
            'passing_percentage': round(passing_percentage, 2),
            'total_semesters': len(semester_marks)
        }
    
    @staticmethod
    def get_performance_trend(student: Dict) -> str:
        """
        Analyze if student performance is improving, declining, or stable.
        """
        semester_marks = StudentDataManager.get_semester_marks(student)
        
        # Calculate trends between consecutive semesters
        improvements = 0
        declines = 0
        
        for i in range(1, len(semester_marks)):
            if semester_marks[i] > semester_marks[i-1]:
                improvements += 1
            elif semester_marks[i] < semester_marks[i-1]:
                declines += 1
        
        if improvements > declines:
            return "Improving"
        elif declines > improvements:
            return "Declining"
        else:
            return "Stable"
    
    @staticmethod
    def clear_cache():
        """
        Clear the cached student data.
        Useful when CSV file is updated.
        """
        cache.delete(StudentDataManager.CACHE_KEY)
