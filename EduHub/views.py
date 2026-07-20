from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Student, Faculty, Course, Subject, Enrollment, Exam, Result
from .forms import StudentForm, FacultyForm, CourseForm, SubjectForm, EnrollmentForm, ExamForm, ResultForm

class SearchableListViewMixin:
    search_fields = []
    model_name = ""
    create_url_name = ""

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get('q')
        if q and self.search_fields:
            query = Q()
            for field in self.search_fields:
                query |= Q(**{f"{field}__icontains": q})
            queryset = queryset.filter(query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '')
        context['model_name'] = self.model_name
        context['create_url_name'] = self.create_url_name
        return context


# Dashboard
class DashboardView(TemplateView):
    template_name = 'EduHub/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['total_courses'] = Course.objects.count()
        context['active_enrollments'] = Enrollment.objects.filter(status='Active').count()
        context['total_faculty'] = Faculty.objects.count()
        
        context['recent_enrollments'] = Enrollment.objects.select_related('student', 'course').order_by('-id')[:5]
        context['recent_results'] = Result.objects.select_related('student', 'exam', 'exam__subject').order_by('-id')[:5]
        return context


# Student Views
class StudentListView(SearchableListViewMixin, ListView):
    model = Student
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['roll_number', 'first_name', 'last_name', 'email']
    model_name = "Student"
    create_url_name = "student-create"

class StudentDetailView(DetailView):
    model = Student
    template_name = 'EduHub/student_detail.html'
    context_object_name = 'student'

class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('student-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Register Student"
        context['back_url'] = reverse_lazy('student-list')
        return context

class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('student-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Student: {self.object}"
        context['back_url'] = reverse_lazy('student-list')
        return context

class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('student-list')


# Faculty Views
class FacultyListView(SearchableListViewMixin, ListView):
    model = Faculty
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['first_name', 'last_name', 'email', 'department']
    model_name = "Faculty"
    create_url_name = "faculty-create"

class FacultyCreateView(CreateView):
    model = Faculty
    form_class = FacultyForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('faculty-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Add Faculty Member"
        context['back_url'] = reverse_lazy('faculty-list')
        return context

class FacultyUpdateView(UpdateView):
    model = Faculty
    form_class = FacultyForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('faculty-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Faculty Member: {self.object}"
        context['back_url'] = reverse_lazy('faculty-list')
        return context

class FacultyDeleteView(DeleteView):
    model = Faculty
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('faculty-list')


# Course Views
class CourseListView(SearchableListViewMixin, ListView):
    model = Course
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['code', 'title']
    model_name = "Course"
    create_url_name = "course-create"

class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('course-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Create Course"
        context['back_url'] = reverse_lazy('course-list')
        return context

class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('course-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Course: {self.object}"
        context['back_url'] = reverse_lazy('course-list')
        return context

class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('course-list')


# Subject Views
class SubjectListView(SearchableListViewMixin, ListView):
    model = Subject
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['code', 'title', 'course__title', 'faculty__first_name', 'faculty__last_name']
    model_name = "Subject"
    create_url_name = "subject-create"

class SubjectCreateView(CreateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('subject-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Add Subject"
        context['back_url'] = reverse_lazy('subject-list')
        return context

class SubjectUpdateView(UpdateView):
    model = Subject
    form_class = SubjectForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('subject-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Subject: {self.object}"
        context['back_url'] = reverse_lazy('subject-list')
        return context

class SubjectDeleteView(DeleteView):
    model = Subject
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('subject-list')


# Enrollment Views
class EnrollmentListView(SearchableListViewMixin, ListView):
    model = Enrollment
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['student__first_name', 'student__last_name', 'student__roll_number', 'course__title', 'course__code', 'status']
    model_name = "Enrollment"
    create_url_name = "enrollment-create"

class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('enrollment-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Enroll Student in Course"
        context['back_url'] = reverse_lazy('enrollment-list')
        return context

class EnrollmentUpdateView(UpdateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('enrollment-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Enrollment: {self.object}"
        context['back_url'] = reverse_lazy('enrollment-list')
        return context

class EnrollmentDeleteView(DeleteView):
    model = Enrollment
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('enrollment-list')


# Exam Views
class ExamListView(SearchableListViewMixin, ListView):
    model = Exam
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['title', 'subject__title', 'subject__code']
    model_name = "Exam"
    create_url_name = "exam-create"

class ExamCreateView(CreateView):
    model = Exam
    form_class = ExamForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('exam-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Create Examination"
        context['back_url'] = reverse_lazy('exam-list')
        return context

class ExamUpdateView(UpdateView):
    model = Exam
    form_class = ExamForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('exam-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Exam: {self.object}"
        context['back_url'] = reverse_lazy('exam-list')
        return context

class ExamDeleteView(DeleteView):
    model = Exam
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('exam-list')


# Result Views
class ResultListView(SearchableListViewMixin, ListView):
    model = Result
    template_name = 'EduHub/list.html'
    context_object_name = 'items'
    search_fields = ['student__first_name', 'student__last_name', 'student__roll_number', 'exam__title']
    model_name = "Result"
    create_url_name = "result-create"

class ResultCreateView(CreateView):
    model = Result
    form_class = ResultForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('result-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Record Exam Result"
        context['back_url'] = reverse_lazy('result-list')
        return context

class ResultUpdateView(UpdateView):
    model = Result
    form_class = ResultForm
    template_name = 'EduHub/form.html'
    success_url = reverse_lazy('result-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Edit Result: {self.object}"
        context['back_url'] = reverse_lazy('result-list')
        return context

class ResultDeleteView(DeleteView):
    model = Result
    template_name = 'EduHub/confirm_delete.html'
    success_url = reverse_lazy('result-list')


# Student Report Card View
class StudentReportCardView(DetailView):
    model = Student
    template_name = 'EduHub/student_report_card.html'
    context_object_name = 'student'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.object
        results = Result.objects.filter(student=student).select_related('exam', 'exam__subject')
        
        total_exams = results.count()
        total_obtained = sum(r.marks_obtained for r in results)
        total_max = sum(r.exam.total_marks for r in results)
        
        overall_percentage = round((total_obtained / total_max) * 100, 2) if total_max > 0 else 0.0
        
        # Determine overall grade
        if total_exams == 0:
            overall_grade = 'N/A'
        elif overall_percentage >= 90:
            overall_grade = 'A+'
        elif overall_percentage >= 80:
            overall_grade = 'A'
        elif overall_percentage >= 70:
            overall_grade = 'B'
        elif overall_percentage >= 60:
            overall_grade = 'C'
        elif overall_percentage >= 50:
            overall_grade = 'D'
        else:
            overall_grade = 'F'

        # Subject-wise aggregates
        subject_summary = {}
        for r in results:
            subj = r.exam.subject
            if subj not in subject_summary:
                subject_summary[subj] = {'obtained': 0, 'max': 0, 'exams_count': 0}
            subject_summary[subj]['obtained'] += r.marks_obtained
            subject_summary[subj]['max'] += r.exam.total_marks
            subject_summary[subj]['exams_count'] += 1

        for subj, stats in subject_summary.items():
            stats['percentage'] = round((stats['obtained'] / stats['max']) * 100, 2) if stats['max'] > 0 else 0.0
            pct = stats['percentage']
            if pct >= 90:
                stats['grade'] = 'A+'
            elif pct >= 80:
                stats['grade'] = 'A'
            elif pct >= 70:
                stats['grade'] = 'B'
            elif pct >= 60:
                stats['grade'] = 'C'
            elif pct >= 50:
                stats['grade'] = 'D'
            else:
                stats['grade'] = 'F'

        context['results'] = results
        context['total_exams'] = total_exams
        context['total_obtained'] = total_obtained
        context['total_max'] = total_max
        context['overall_percentage'] = overall_percentage
        context['overall_grade'] = overall_grade
        context['subject_summary'] = subject_summary
        return context
