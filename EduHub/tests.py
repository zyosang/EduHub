from django.test import TestCase
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from datetime import date
from decimal import Decimal
from django import forms
from .models import Student, Faculty, Course, Subject, Enrollment, Exam, Result
from .forms import ResultForm

class EduHubModelTests(TestCase):
    def setUp(self):
        # Set up sample data for testing
        self.student = Student.objects.create(
            roll_number="STU001",
            first_name="Jane",
            last_name="Doe",
            email="jane.doe@example.com",
            date_of_birth=date(2005, 5, 12),
            phone="1234567890"
        )
        
        self.faculty = Faculty.objects.create(
            first_name="John",
            last_name="Smith",
            email="john.smith@example.com",
            department="Computer Science",
            phone="0987654321"
        )
        
        self.course = Course.objects.create(
            code="CS101",
            title="Introduction to Computer Science",
            credits=4
        )
        
        self.subject = Subject.objects.create(
            code="CS101-S",
            title="Programming Basics",
            course=self.course,
            faculty=self.faculty
        )

    def test_student_creation(self):
        """Test that student model registers and prints representation correctly."""
        self.assertEqual(str(self.student), "Jane Doe (STU001)")
        self.assertEqual(self.student.first_name, "Jane")

    def test_duplicate_student_roll_number(self):
        """Test that duplicate roll numbers raise an IntegrityError."""
        with self.assertRaises(IntegrityError):
            Student.objects.create(
                roll_number="STU001", # Duplicate
                first_name="Bob",
                last_name="Jones",
                email="bob.jones@example.com",
                date_of_birth=date(2004, 1, 1),
                phone="1112223333"
            )

    def test_faculty_representation(self):
        """Test faculty string representation."""
        self.assertEqual(str(self.faculty), "John Smith")

    def test_enrollment_uniqueness(self):
        """Test that a student cannot be enrolled in the same course twice."""
        Enrollment.objects.create(
            student=self.student,
            course=self.course,
            enrollment_date=date(2026, 1, 15),
            status='Active'
        )
        
        with self.assertRaises(IntegrityError):
            Enrollment.objects.create(
                student=self.student,
                course=self.course, # Duplicate student-course pair
                enrollment_date=date(2026, 1, 20),
                status='Active'
            )

    def test_grade_calculation(self):
        """Test the grade property based on different score percentages."""
        exam = Exam.objects.create(
            title="Midterm Exam",
            subject=self.subject,
            exam_date=date(2026, 3, 10),
            total_marks=100
        )
        
        # Test 95% -> A+
        res_aplus = Result.objects.create(student=self.student, exam=exam, marks_obtained=Decimal("95.00"))
        self.assertEqual(res_aplus.grade, "A+")
        
        # Test 85% -> A
        res_aplus.marks_obtained = Decimal("85.00")
        res_aplus.save()
        self.assertEqual(res_aplus.grade, "A")
        
        # Test 75% -> B
        res_aplus.marks_obtained = Decimal("75.00")
        res_aplus.save()
        self.assertEqual(res_aplus.grade, "B")

        # Test 65% -> C
        res_aplus.marks_obtained = Decimal("65.00")
        res_aplus.save()
        self.assertEqual(res_aplus.grade, "C")

        # Test 55% -> D
        res_aplus.marks_obtained = Decimal("55.00")
        res_aplus.save()
        self.assertEqual(res_aplus.grade, "D")

        # Test 45% -> F
        res_aplus.marks_obtained = Decimal("45.00")
        res_aplus.save()
        self.assertEqual(res_aplus.grade, "F")


class EduHubFormTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            roll_number="STU002",
            first_name="Alice",
            last_name="Wonder",
            email="alice@example.com",
            date_of_birth=date(2006, 2, 2),
            phone="2223334444"
        )
        self.course = Course.objects.create(code="MATH101", title="Maths", credits=3)
        self.subject = Subject.objects.create(code="MATH101-S", title="Calculus", course=self.course)
        self.exam = Exam.objects.create(
            title="Final Exam",
            subject=self.subject,
            exam_date=date(2026, 6, 1),
            total_marks=50
        )

    def test_result_form_validation(self):
        """Test validation constraints on ResultForm marks."""
        # Valid marks
        form = ResultForm(data={
            'student': self.student.pk,
            'exam': self.exam.pk,
            'marks_obtained': 45.00
        })
        self.assertTrue(form.is_valid())

        # Exceeding marks
        form_invalid = ResultForm(data={
            'student': self.student.pk,
            'exam': self.exam.pk,
            'marks_obtained': 55.00 # Max is 50
        })
        self.assertFalse(form_invalid.is_valid())
        self.assertIn("Marks obtained (55.0) cannot exceed exam's total marks (50).", form_invalid.non_field_errors())

        # Negative marks
        form_negative = ResultForm(data={
            'student': self.student.pk,
            'exam': self.exam.pk,
            'marks_obtained': -5.00
        })
        self.assertFalse(form_negative.is_valid())
        self.assertIn("Marks obtained cannot be negative.", form_negative.non_field_errors())
