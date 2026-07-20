# EduHub Administration Portal

EduHub is a clean, production-ready, full-stack Django application designed to serve as a minimal, professional administrative dashboard for educational institutions.

## Application Screenshots

### Dashboard
![Dashboard Overview](./screenshots/dashboard.JPG)
### Examination & Results Module
![Create Examination](./screenshots/exam.JPG)
### Result
![Result](./screenshots/result.JPG)
### Faculty
![Faculty](./screenshots/faculty.JPG)
### Students
![Students](./screenshots/students.JPG)
### Subjects
![Subjects](./screenshots/subjects.JPG)
### Enrollments
![Enrollments](./screenshots/enrollments.JPG)
### Courses
![Courses](./screenshots/courses.JPG)
### Backend
![Backend](./screenshots/backend.JPG)
### runserver
![runserver](./screenshots/runserver.JPG)


## Features

- Dynamic Database Fallback Strategy: Production-ready PostgreSQL connection setup that automatically falls back to SQLite3 if PostgreSQL is unavailable.
- Academic Dashboard: High-level statistical summaries (Total Students, Active Enrollments, Faculty counts, Courses) with quick activity logs.
- Full CRUD Support: Manage students, faculty members, courses, subjects, enrollments, examinations, and result listings.
- Academic Report Cards: Dynamic transcript-style reports showing student GPA/overall percentages, grades, and subject-by-subject score aggregations.
- Tailwind CSS UI: Styled administrative workspace with a Slate/Navy palette, sidebar navigation, responsive forms, and status badges.

---

1. Setup & Execution Instructions

Prerequisites
- Python: Version 3.10 or higher
- Django: Version 5.x
- PostgreSQL: (Optional) For production deployment

### Environment Setup

1. **Clone & Navigate**:
   ```bash
   cd "g:\cs projects\EduHub"
   ```

2. **Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install django psycopg psycopg-binary
   ```

### Database Connection and Fallback Strategy

The database connection in [settings.py](file:///g:/cs projects/EduHub/EduHub/settings.py) dynamically tests database parameters:
- It checks for environmental variables: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT`.
- If present, it attempts to open a socket connection to PostgreSQL using `psycopg.connect`.
- If the connection succeeds, it configures Django to run on PostgreSQL.
- If PostgreSQL variables are missing, or the socket connection test fails (e.g., database not running, wrong credentials), it prints a warning to `stderr` and fallback-configures a local SQLite3 file database (`db.sqlite3`).

To run on PostgreSQL, set the environment variables in your terminal:
```powershell
$env:DB_NAME="student"
$env:DB_USER="postgres"
$env:DB_PASSWORD="zyosang"
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
```

### Running the Application

1. **Create Migrations**:
   ```bash
   python manage.py makemigrations EduHub
   ```

2. **Apply Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Create Admin Superuser**:
   ```bash
   python manage.py createsuperuser
   ```

4. **Run Unit Tests**:
   ```bash
   python manage.py test
   ```

5. **Start Dev Server**:
   ```bash
   python manage.py runserver
   ```
   Open your browser and navigate to `http://127.0.0.1:8000/`.

---

## 2. Database Schema Breakdown

The schema consists of seven principal models structured to manage core academic logistics.

```mermaid
erDiagram
    FACULTY ||--o{ SUBJECT : teaches
    COURSE ||--o{ SUBJECT : contains
    COURSE ||--o{ ENROLLMENT : registers
    STUDENT ||--o{ ENROLLMENT : signs
    STUDENT ||--o{ RESULT : obtains
    EXAM ||--o{ RESULT : scores
    SUBJECT ||--o{ EXAM : schedules

    FACULTY {
        int id PK
        string first_name
        string last_name
        string email UK
        string department
        string phone
    }

    STUDENT {
        int id PK
        string roll_number UK
        string first_name
        string last_name
        string email UK
        date date_of_birth
        string phone
    }

    COURSE {
        int id PK
        string code UK
        string title
        int credits
    }

    SUBJECT {
        int id PK
        string code UK
        string title
        int course_id FK
        int faculty_id FK
    }

    ENROLLMENT {
        int id PK
        int student_id FK
        int course_id FK
        date enrollment_date
        string status
    }

    EXAM {
        int id PK
        string title
        int subject_id FK
        date exam_date
        int total_marks
    }

    RESULT {
        int id PK
        int student_id FK
        int exam_id FK
        decimal marks_obtained
    }
```

### Entity Attributes & Constraints

#### Faculty
- Represents instructors teaching subjects.
- **Constraints**: Email is unique.

#### Student
- Represents enrolled learners.
- **Constraints**: Roll number and email are unique.

#### Course
- Represents structural academic programmes.
- **Constraints**: Course code is unique.

#### Subject
- Specific topics within a course.
- **Relationships**: Foreign key to `Course` (Cascade) and `Faculty` (Set Null, Optional).
- **Constraints**: Subject code is unique.

#### Enrollment
- Connects students to courses.
- **Relationships**: Foreign key to `Student` and `Course` (Cascade).
- **Constraints**: Unique combination of `(student, course)`.

#### Exam
- Evaluative tests assigned to subjects.
- **Relationships**: Foreign key to `Subject` (Cascade).

#### Result
- Exam grades obtained by students.
- **Relationships**: Foreign key to `Student` and `Exam` (Cascade).
- **Constraints**: Unique combination of `(student, exam)`.

---

## 3. Database Normalization Analysis

To ensure production stability, decrease redundancy, and protect structural integrity, the database design conforms to the Third Normal Form (3NF).

### First Normal Form (1NF)
A schema is in 1NF if all attribute values are atomic (each cell contains a single value) and each relation contains a primary key.
- **EduHub Compliance**: All fields (`first_name`, `email`, `date_of_birth`, etc.) store scalar, indivisible values. There are no repeating multi-valued arrays or lists. All models have a primary key (`id` generated as `BigAutoField` by Django).

### Second Normal Form (2NF)
A schema is in 2NF if it is in 1NF and every non-prime attribute is fully functionally dependent on the entire primary key (no partial dependency on composite primary keys).
- **EduHub Compliance**: Single-key entities (`Student`, `Faculty`, `Course`, `Subject`, `Exam`) automatically comply with 2NF as their primary keys are single attributes (`id`).
- For composite-relationship tables `Enrollment` and `Result`, constraints restrict entries, but their structural identifiers in the physical schema are single surrogates (`id`). Even if treated as having logical composite keys `(student_id, course_id)` or `(student_id, exam_id)`, their attributes (e.g., `enrollment_date`, `status`, `marks_obtained`) depend on the *entirety* of the relation pairing, not a subset. Thus, there are no partial dependencies.

### Third Normal Form (3NF)
A schema is in 3NF if it is in 2NF and there is no transitive functional dependency (no non-prime attribute depends on another non-prime attribute; all attributes depend strictly on the primary key).
- **EduHub Compliance**: All non-prime columns relate directly to the record primary key. For example, in the `Student` entity, email and telephone are attributes of the student identifier alone.
- **Calculated Properties**: Storing exam grades (like 'A', 'B', etc.) directly in the database would create a transitive dependency on `marks_obtained` (as `marks_obtained` determines `grade`). To guarantee strict 3NF compliance:
  - The `Result` model does *not* store a `grade` column.
  - Instead, `grade` is computed dynamically as a model `@property` method using `marks_obtained` and `exam.total_marks`. This removes the transitive dependency and ensures the DB remains 3NF compliant.
