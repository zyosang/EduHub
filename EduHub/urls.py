"""
URL configuration for EduHub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from EduHub import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Dashboard
    path('', views.DashboardView.as_view(), name='dashboard'),
    
    # Students
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/add/', views.StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student-update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),
    path('students/<int:pk>/report-card/', views.StudentReportCardView.as_view(), name='student-report-card'),
    
    # Faculty
    path('faculty/', views.FacultyListView.as_view(), name='faculty-list'),
    path('faculty/add/', views.FacultyCreateView.as_view(), name='faculty-create'),
    path('faculty/<int:pk>/edit/', views.FacultyUpdateView.as_view(), name='faculty-update'),
    path('faculty/<int:pk>/delete/', views.FacultyDeleteView.as_view(), name='faculty-delete'),
    
    # Courses
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/add/', views.CourseCreateView.as_view(), name='course-create'),
    path('courses/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course-update'),
    path('courses/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course-delete'),
    
    # Subjects
    path('subjects/', views.SubjectListView.as_view(), name='subject-list'),
    path('subjects/add/', views.SubjectCreateView.as_view(), name='subject-create'),
    path('subjects/<int:pk>/edit/', views.SubjectUpdateView.as_view(), name='subject-update'),
    path('subjects/<int:pk>/delete/', views.SubjectDeleteView.as_view(), name='subject-delete'),
    
    # Enrollments
    path('enrollments/', views.EnrollmentListView.as_view(), name='enrollment-list'),
    path('enrollments/add/', views.EnrollmentCreateView.as_view(), name='enrollment-create'),
    path('enrollments/<int:pk>/edit/', views.EnrollmentUpdateView.as_view(), name='enrollment-update'),
    path('enrollments/<int:pk>/delete/', views.EnrollmentDeleteView.as_view(), name='enrollment-delete'),
    
    # Exams
    path('exams/', views.ExamListView.as_view(), name='exam-list'),
    path('exams/add/', views.ExamCreateView.as_view(), name='exam-create'),
    path('exams/<int:pk>/edit/', views.ExamUpdateView.as_view(), name='exam-update'),
    path('exams/<int:pk>/delete/', views.ExamDeleteView.as_view(), name='exam-delete'),
    
    # Results
    path('results/', views.ResultListView.as_view(), name='result-list'),
    path('results/add/', views.ResultCreateView.as_view(), name='result-create'),
    path('results/<int:pk>/edit/', views.ResultUpdateView.as_view(), name='result-update'),
    path('results/<int:pk>/delete/', views.ResultDeleteView.as_view(), name='result-delete'),
]
