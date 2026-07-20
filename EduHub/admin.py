from django.contrib import admin
from .models import Faculty, Student, Course, Subject, Enrollment, Exam, Result

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'department', 'phone')
    search_fields = ('first_name', 'last_name', 'email', 'department')
    list_filter = ('department',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('roll_number', 'first_name', 'last_name', 'email', 'date_of_birth', 'phone')
    search_fields = ('roll_number', 'first_name', 'last_name', 'email')
    list_filter = ('date_of_birth',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'credits')
    search_fields = ('code', 'title')
    list_filter = ('credits',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('code', 'title', 'course', 'faculty')
    search_fields = ('code', 'title', 'course__title', 'faculty__first_name', 'faculty__last_name')
    list_filter = ('course', 'faculty')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrollment_date', 'status')
    search_fields = ('student__first_name', 'student__last_name', 'student__roll_number', 'course__title', 'course__code')
    list_filter = ('status', 'enrollment_date', 'course')


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'exam_date', 'total_marks')
    search_fields = ('title', 'subject__title', 'subject__code')
    list_filter = ('exam_date', 'subject')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'exam', 'marks_obtained', 'get_grade')
    search_fields = ('student__first_name', 'student__last_name', 'student__roll_number', 'exam__title')
    list_filter = ('exam', 'student')

    def get_grade(self, obj):
        return obj.grade
    get_grade.short_description = 'Grade'
