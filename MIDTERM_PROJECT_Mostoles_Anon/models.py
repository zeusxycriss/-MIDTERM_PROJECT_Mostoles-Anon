"""
Academic Management System - Model Classes
Demonstrates OOP concepts: inheritance, multiple inheritance, polymorphism, operator overloading
"""

from typing import Optional, List

class Person:
    """Base class for all people in the academic system"""
    
    def __init__(self, person_id: str, name: str, email: str):
        """
        Initialize a Person object
        
        Args:
            person_id: Unique identifier
            name: Full name
            email: Email address
        """
        self.person_id = person_id
        self.name = name
        self.email = email
    
    def get_info(self) -> str:
        """Get basic information - to be overridden by subclasses"""
        return "Person: " + self.name + " (" + self.email + ")"
    
    def get_role(self) -> str:
        """Get the role of this person - polymorphic method"""
        return "Person"
    
    def __str__(self) -> str:
        """String representation of person"""
        role = self.get_role()
        return role + ": " + self.name + " (ID: " + self.person_id + ")"
    
    def __eq__(self, other) -> bool:
        """Operator overload: equality based on person_id"""
        if not isinstance(other, Person):
            return False
        return self.person_id == other.person_id
    
    def __lt__(self, other) -> bool:
        """Operator overload: compare by name alphabetically"""
        if not isinstance(other, Person):
            return NotImplemented
        return self.name < other.name


class Student(Person):
    """Student class - inherits from Person"""
    
    def __init__(self, person_id: str, name: str, email: str, 
                 year_level: int = 1, gpa: float = 0.0):
        """
        Initialize a Student object
        
        Args:
            person_id: Unique identifier
            name: Full name
            email: Email address
            year_level: Year level (1-4)
            gpa: Grade point average
        """
        super().__init__(person_id, name, email)
        self.year_level = year_level
        self.gpa = gpa
        self.enrolled_courses: List[str] = []
    
    def get_info(self) -> str:
        """Override: Get student-specific information"""
        gpa_str = str(round(self.gpa, 2))
        return "Student: " + self.name + ", Year " + str(self.year_level) + ", GPA: " + gpa_str
    
    def get_role(self) -> str:
        """Override: Return role as Student"""
        return "Student"
    
    def enroll_course(self, course_code: str) -> None:
        """Enroll in a course"""
        if course_code not in self.enrolled_courses:
            self.enrolled_courses.append(course_code)
    
    def drop_course(self, course_code: str) -> None:
        """Drop a course"""
        if course_code in self.enrolled_courses:
            self.enrolled_courses.remove(course_code)
    
    def __add__(self, other):
        """Operator overload: Add GPA (for averaging)"""

        if isinstance(other, Student):
            return self.gpa + other.gpa
     
        elif isinstance(other, (int, float)):
            return self.gpa + other
       
        return NotImplemented


class Faculty(Person):
    """Faculty class - inherits from Person"""
    
    def __init__(self, person_id: str, name: str, email: str, 
                 department: str = "General", rank: str = "Instructor"):
        """
        Initialize a Faculty object
        
        Args:
            person_id: Unique identifier
            name: Full name
            email: Email address
            department: Department name
            rank: Academic rank
        """

        super().__init__(person_id, name, email)
        self.department = department
        self.rank = rank
        self.teaching_courses: List[str] = []
    
    def get_info(self) -> str:
        """Override: Get faculty-specific information"""
        return "Faculty: " + self.name + ", " + self.rank + ", Dept: " + self.department
    
    def get_role(self) -> str:
        """Override: Return role as Faculty"""
        return "Faculty"
    
    def assign_course(self, course_code: str) -> None:
        """Assign a course to teach"""
    
        if course_code not in self.teaching_courses:
            self.teaching_courses.append(course_code)
    
    def remove_course(self, course_code: str) -> None:
        """Remove a teaching assignment"""
       
        if course_code in self.teaching_courses:
            self.teaching_courses.remove(course_code)


class Teachable:
    """Mixin class for teaching capabilities"""
    
    def __init__(self):
        """Initialize teaching properties"""
        self.can_teach = True
        self.office_hours: str = "TBA"
    
    def set_office_hours(self, hours: str) -> None:
        """Set office hours"""
        self.office_hours = hours
    
    def get_teaching_info(self) -> str:
        """Get teaching-related information"""
        return "Office Hours: " + self.office_hours


class TeachingAssistant(Student, Teachable):
    """
    TeachingAssistant - demonstrates multiple inheritance
    Inherits from both Student and Teachable
    """
    
    def __init__(self, person_id: str, name: str, email: str, 
                 year_level: int = 3, gpa: float = 0.0, 
                 assisting_course: str = ""):
        """
        Initialize a TeachingAssistant object
        
        Args:
            person_id: Unique identifier
            name: Full name
            email: Email address
            year_level: Year level (usually 3 or 4)
            gpa: Grade point average
            assisting_course: Course code they're assisting
        """
       
        Student.__init__(self, person_id, name, email, year_level, gpa)
   
        Teachable.__init__(self)
    
        self.assisting_course = assisting_course
    
    def get_info(self) -> str:
        """Override: Get TA-specific information"""
        gpa_str = str(round(self.gpa, 2))
        info = "Teaching Assistant: " + self.name + ", Year " + str(self.year_level) + ", GPA: " + gpa_str
        
        if self.assisting_course:
            info = info + ", Assisting: " + self.assisting_course
        return info
    
    def get_role(self) -> str:
        """Override: Return role as Teaching Assistant"""
        return "Teaching Assistant"


class Course:
    """Course class representing an academic course"""
    
    def __init__(self, course_code: str, course_name: str, 
                 credits: int = 3, max_students: int = 40):
        """
        Initialize a Course object
        
        Args:
            course_code: Unique course code
            course_name: Full course name
            credits: Number of credits
            max_students: Maximum enrollment capacity
        """
        self.course_code = course_code
        self.course_name = course_name
        self.credits = credits
        self.max_students = max_students
        self.instructor_id: Optional[str] = None
        self.enrolled_student_ids: List[str] = []
    
    def get_role(self) -> str:
        """Polymorphic method - returns entity type"""
        return "Course"
    
    def __str__(self) -> str:
        """String representation of course"""
        credits_str = str(self.credits)
        return "Course: " + self.course_code + " - " + self.course_name + " (" + credits_str + " credits)"
    
    def __len__(self) -> int:
        """Operator overload: Return number of enrolled students"""
        return len(self.enrolled_student_ids)
    
    def __add__(self, other):
        """Operator overload: Add credits together"""
      
        if isinstance(other, Course):
            return self.credits + other.credits
       
        elif isinstance(other, (int, float)):
            return self.credits + other
        
        return NotImplemented
    
    def is_full(self) -> bool:
        """Check if course is at capacity"""
        current_enrollment = len(self.enrolled_student_ids)
        return current_enrollment >= self.max_students


class Enrollment:
    """Enrollment class linking students to courses"""
    
    def __init__(self, enrollment_id: str, student_id: str, 
                 course_code: str, semester: str = "Fall 2025"):
        """
        Initialize an Enrollment object
        
        Args:
            enrollment_id: Unique enrollment identifier
            student_id: Student's ID
            course_code: Course code
            semester: Semester of enrollment
        """
        self.enrollment_id = enrollment_id
        self.student_id = student_id
        self.course_code = course_code
        self.semester = semester
        self.grade: Optional[float] = None
        self.status: str = "Active"
    
    def get_role(self) -> str:
        """Polymorphic method - returns entity type"""
        return "Enrollment"
    
    def __str__(self) -> str:
        """String representation of enrollment"""
       
        result = "Enrollment: " + self.student_id + " -> " + self.course_code + " (" + self.semester + ")"
     
        if self.grade:
            grade_str = str(self.grade)
            result = result + ", Grade: " + grade_str
        return result
    
    def __eq__(self, other) -> bool:
        """Operator overload: Equality based on enrollment_id"""
       
        if not isinstance(other, Enrollment):
            return False
        
        return self.enrollment_id == other.enrollment_id
    
    def set_grade(self, grade: float) -> None:
        """Set the grade for this enrollment"""
        self.grade = grade
    
    def drop(self) -> None:
        """Drop this enrollment"""
        self.status = "Dropped"