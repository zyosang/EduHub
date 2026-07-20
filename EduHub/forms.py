from django import forms
from .models import Student, Faculty, Course, Subject, Enrollment, Exam, Result

class TailwindStyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({
                    'class': 'h-4 w-4 rounded border-slate-300 text-indigo-600 focus:ring-indigo-600'
                })
            elif isinstance(field.widget, (forms.DateInput, forms.DateTimeInput)):
                field.widget.attrs.update({
                    'class': 'block w-full rounded-md border-0 py-2 text-slate-900 shadow-sm ring-1 ring-inset ring-slate-300 focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-sm sm:leading-6 px-3',
                    'type': 'date'
                })
            else:
                field.widget.attrs.update({
                    'class': 'block w-full rounded-md border-0 py-2 text-slate-900 shadow-sm ring-1 ring-inset ring-slate-300 placeholder:text-slate-400 focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-sm sm:leading-6 px-3'
                })


class StudentForm(TailwindStyledModelForm):
    class Meta:
        model = Student
        fields = ['roll_number', 'first_name', 'last_name', 'email', 'date_of_birth', 'phone']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }


class FacultyForm(TailwindStyledModelForm):
    class Meta:
        model = Faculty
        fields = ['first_name', 'last_name', 'email', 'department', 'phone']


class CourseForm(TailwindStyledModelForm):
    class Meta:
        model = Course
        fields = ['code', 'title', 'credits']


class SubjectForm(TailwindStyledModelForm):
    class Meta:
        model = Subject
        fields = ['code', 'title', 'course', 'faculty']


class EnrollmentForm(TailwindStyledModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course', 'enrollment_date', 'status']
        widgets = {
            'enrollment_date': forms.DateInput(attrs={'type': 'date'}),
        }


class ExamForm(TailwindStyledModelForm):
    class Meta:
        model = Exam
        fields = ['title', 'subject', 'exam_date', 'total_marks']
        widgets = {
            'exam_date': forms.DateInput(attrs={'type': 'date'}),
        }


class ResultForm(TailwindStyledModelForm):
    class Meta:
        model = Result
        fields = ['student', 'exam', 'marks_obtained']

    def clean(self):
        cleaned_data = super().clean()
        exam = cleaned_data.get('exam')
        marks_obtained = cleaned_data.get('marks_obtained')

        if exam and marks_obtained is not None:
            if marks_obtained < 0:
                raise forms.ValidationError("Marks obtained cannot be negative.")
            if marks_obtained > exam.total_marks:
                raise forms.ValidationError(
                    f"Marks obtained ({marks_obtained}) cannot exceed exam's total marks ({exam.total_marks})."
                )
        return cleaned_data
