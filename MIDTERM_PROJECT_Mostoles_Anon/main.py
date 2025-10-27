"""
Academic Management System - Main CLI Application
"""

from models import Person, Student, Faculty, TeachingAssistant, Course, Enrollment
from entity_collections import EntityCollection
from typing import List


class AcademicSystem:
    """Main system managing all entities"""
    
    def __init__(self):
        """Initialize the academic system with collections"""
        self.students = EntityCollection("Students")
        self.faculty = EntityCollection("Faculty")
        self.tas = EntityCollection("Teaching Assistants")
        self.courses = EntityCollection("Courses")
        self.enrollments = EntityCollection("Enrollments")
        
        self._load_sample_data()
    
    def _load_sample_data(self) -> None:
        """Load initial sample data"""
        # Sample students
        s1 = Student("S001", "Moscov", "moscov@gmail.com", 2, 3.5)
        s2 = Student("S002", "Bruno", "bruno@gmail.com", 3, 3.8)
        s3 = Student("S003", "Roger", "roger@gmail.com", 1, 3.2)
        
        self.students.add(s1)
        self.students.add(s2)
        self.students.add(s3)
        
        # Sample faculty
        f1 = Faculty("F001", "Ms. Lyla", "lyla@university.edu", "Computer Science", "Professor")
        f2 = Faculty("F002", "Mr. Balmond", "balmond@university.edu", "Mathematics", "Associate Professor")
        
        self.faculty.add(f1)
        self.faculty.add(f2)
    
        ta1 = TeachingAssistant("TA001", "Chou", "chou@university.edu", 4, 3.9, "CS101")
        ta1.set_office_hours("Mon/Wed 2-4 PM")
        self.tas.add(ta1)
        
        # Sample courses
        c1 = Course("CS101", "Introduction to Programming", 3, 30)
        c2 = Course("CS102", "Data Structures", 3, 25)
        c3 = Course("MATH201", "Calculus I", 4, 35)
        
        self.courses.add(c1)
        self.courses.add(c2)
        self.courses.add(c3)
    
    def display_menu(self) -> None:
        """Display main menu"""
        print("\n" + "="*60)
        print("\t\tACADEMIC MANAGEMENT SYSTEM")
        print("="*60)
        print("1.  Student Management")
        print("2.  Faculty Management")
        print("3.  Teaching Assistant Management")
        print("4.  Course Management")
        print("5.  Enrollment Management")
        print("6.  Demonstrate Polymorphism")
        print("7.  Demonstrate Operator Overloading")
        print("8.  Demonstrate Array Operations")
        print("9.  Demonstrate Array Algorithm")
        print("0.  Exit")
        print("="*60)
    
    def student_menu(self) -> None:
        """Student CRUD operations"""
        while True:
            print("\n--- STUDENT MANAGEMENT ---")
            print("1. Add Student")
            print("2. List Students")
            print("3. Update Student")
            print("4. Remove Student")
            print("0. Back")
            
            choice = input("\nChoice: ").strip()
            
            if choice == "1":
                self._add_student()
            elif choice == "2":
                self._list_students()
            elif choice == "3":
                self._update_student()
            elif choice == "4":
                self._remove_student()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def _add_student(self) -> None:
        """Add a new student"""
        print("\n--- Add New Student ---")
        student_id = input("Student ID: ").strip().upper()
        
        if self.students.find_by_id(student_id, 'person_id') is not None:
            print("Error: Student ID already exists!")
            return
        
        name = input("Name: ").strip()
        email = input("Email: ").strip()
        
        while True:
            try:
                year_level = int(input("Year Level (1-4): ").strip())
                if 1 <= year_level <= 4:
                    break
                print("Year level must be between 1 and 4.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        while True:
            try:
                gpa = float(input("GPA (0.0-4.0): ").strip())
                if 0.0 <= gpa <= 4.0:
                    break
                print("GPA must be between 0.0 and 4.0.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        student = Student(student_id, name, email, year_level, gpa)
        self.students.add(student)
        print(f"Student added successfully: {student}")
    
    def _list_students(self) -> None:
        """List all students"""
        print("\n--- All Students ---")
        students = self.students.get_all()
        
        if not students:
            print("No students found.")
            return
        
        for i, student in enumerate(students, 1):
            print(f"{i}. ID: {student.person_id} - {student.get_info()}")
            if student.enrolled_courses:
                print(f"   Enrolled: {', '.join(student.enrolled_courses)}")
    
    def _update_student(self) -> None:
        """Update student information"""
        print("\n--- Update Student ---")
        student_id = input("Student ID: ").strip().upper()
        
        student = self.students.find_by_id(student_id, 'person_id')
        if student is None:
            print("Error: Student not found!")
            return
        
        print(f"Current info: {student.get_info()}")
        print("\nLeave blank to keep current value")
        
        name = input(f"Name [{student.name}]: ").strip()
        if name:
            student.name = name
        
        email = input(f"Email [{student.email}]: ").strip()
        if email:
            student.email = email
        
        year_input = input(f"Year Level [{student.year_level}]: ").strip()
        if year_input:
            try:
                year_level = int(year_input)
                if 1 <= year_level <= 4:
                    student.year_level = year_level
                else:
                    print("Invalid year level. Keeping current value.")
            except ValueError:
                print("Invalid input. Keeping current value.")
        
        gpa_input = input(f"GPA [{student.gpa}]: ").strip()
        if gpa_input:
            try:
                gpa = float(gpa_input)
                if 0.0 <= gpa <= 4.0:
                    student.gpa = gpa
                else:
                    print("Invalid GPA. Keeping current value.")
            except ValueError:
                print("Invalid input. Keeping current value.")
        
        print(f"✓ Student updated: {student.get_info()}")
    
    def _remove_student(self) -> None:
        """Remove a student"""
        print("\n--- Remove Student ---")
        student_id = input("Student ID: ").strip().upper()
        
        student = self.students.find_by_id(student_id, 'person_id')
        if student is None:
            print("Error: Student not found!")
            return
        
        # Check for active enrollments
        active_enrollments = []
        for enrollment in self.enrollments.get_all():
            if enrollment.student_id == student_id:
                active_enrollments.append(enrollment)
        
        if active_enrollments:
            print(f"Warning: Student has {len(active_enrollments)} active enrollment(s):")
            for enr in active_enrollments:
                print(f"  - {enr.course_code}")
            confirm = input("Remove student AND all enrollments? (yes/no): ").strip().lower()
        else:
            confirm = input(f"Remove {student.name}? (yes/no): ").strip().lower()
        
        if confirm == "yes":
            for enrollment in active_enrollments:
                self.enrollments.remove(enrollment)

                course = self.courses.find_by_id(enrollment.course_code, 'course_code')
                if course and student_id in course.enrolled_student_ids:
                    course.enrolled_student_ids.remove(student_id)
            
            self.students.remove(student)
            print("✓ Student removed successfully.")
        else:
            print("Removal cancelled.")
    
    def faculty_menu(self) -> None:
        """Faculty CRUD operations"""
        while True:
            print("\n--- FACULTY MANAGEMENT ---")
            print("1. Add Faculty")
            print("2. List Faculty")
            print("3. Update Faculty")
            print("4. Remove Faculty")
            print("0. Back")
            
            choice = input("\nChoice: ").strip()
            
            if choice == "1":
                self._add_faculty()
            elif choice == "2":
                self._list_faculty()
            elif choice == "3":
                self._update_faculty()
            elif choice == "4":
                self._remove_faculty()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def _add_faculty(self) -> None:
        """Add a new faculty member"""
        print("\n--- Add New Faculty ---")
        faculty_id = input("Faculty ID: ").strip().upper()
        
        if self.faculty.find_by_id(faculty_id, 'person_id') is not None:
            print("Error: Faculty ID already exists!")
            return
        
        name = input("Name: ").strip()
        email = input("Email: ").strip()
        department = input("Department: ").strip()
        rank = input("Rank (e.g., Professor, Associate Professor): ").strip()
        
        faculty = Faculty(faculty_id, name, email, department, rank)
        self.faculty.add(faculty)
        print(f"✓ Faculty added successfully: {faculty}")
    
    def _list_faculty(self) -> None:
        """List all faculty"""
        print("\n--- All Faculty ---")
        faculty_list = self.faculty.get_all()
        
        if not faculty_list:
            print("No faculty found.")
            return
        
        for i, faculty in enumerate(faculty_list, 1):
            print(f"{i}. ID: {faculty.person_id} - {faculty.get_info()}")
            if faculty.teaching_courses:
                print(f"   Teaching: {', '.join(faculty.teaching_courses)}")
    
    def _update_faculty(self) -> None:
        """Update faculty information"""
        print("\n--- Update Faculty ---")
        faculty_id = input("Faculty ID: ").strip().upper()
        
        faculty = self.faculty.find_by_id(faculty_id, 'person_id')
        if faculty is None:
            print("Error: Faculty not found!")
            return
        
        print(f"Current info: {faculty.get_info()}")
        print("\nLeave blank to keep current value")
        
        name = input(f"Name [{faculty.name}]: ").strip()
        if name:
            faculty.name = name
        
        email = input(f"Email [{faculty.email}]: ").strip()
        if email:
            faculty.email = email
        
        department = input(f"Department [{faculty.department}]: ").strip()
        if department:
            faculty.department = department
        
        rank = input(f"Rank [{faculty.rank}]: ").strip()
        if rank:
            faculty.rank = rank
        
        print(f"Faculty updated: {faculty.get_info()}")
    
    def _remove_faculty(self) -> None:
        """Remove a faculty member"""
        print("\n--- Remove Faculty ---")
        faculty_id = input("Faculty ID: ").strip().upper()
        
        faculty = self.faculty.find_by_id(faculty_id, 'person_id')
        if faculty is None:
            print("Error: Faculty not found!")
            return
        
        confirm = input(f"Remove {faculty.name}? (yes/no): ").strip().lower()
        if confirm == "yes":
            self.faculty.remove(faculty)
            print("Faculty removed successfully.")
        else:
            print("Removal cancelled.")
    
    def ta_menu(self) -> None:
        """Teaching Assistant CRUD operations"""
        while True:
            print("\n--- TEACHING ASSISTANT MANAGEMENT ---")
            print("1. Add Teaching Assistant")
            print("2. List Teaching Assistants")
            print("3. Update Teaching Assistant")
            print("4. Remove Teaching Assistant")
            print("5. Set Office Hours")
            print("0. Back")
            
            choice = input("\nChoice: ").strip()
            
            if choice == "1":
                self._add_ta()
            elif choice == "2":
                self._list_tas()
            elif choice == "3":
                self._update_ta()
            elif choice == "4":
                self._remove_ta()
            elif choice == "5":
                self._set_ta_office_hours()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def _add_ta(self) -> None:
        """Add a new teaching assistant"""
        print("\n--- Add New Teaching Assistant ---")
        ta_id = input("TA ID: ").strip().upper()
        
        if self.tas.find_by_id(ta_id, 'person_id') is not None:
            print("Error: TA ID already exists!")
            return
        
        name = input("Name: ").strip()
        email = input("Email: ").strip()
        
        while True:
            try:
                year_level = int(input("Year Level (3-4): ").strip())
                if year_level >= 3:
                    break
                print("TAs must be year 3 or above.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        while True:
            try:
                gpa = float(input("GPA (must be 3.0+): ").strip())
                if gpa >= 3.0:
                    break
                print("TAs must have GPA of 3.0 or higher.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        assisting_course = input("Assisting Course Code (optional): ").strip().upper()
        
        ta = TeachingAssistant(ta_id, name, email, year_level, gpa, assisting_course)
        self.tas.add(ta)
        print(f"Teaching Assistant added successfully: {ta}")
    
    def _list_tas(self) -> None:
        """List all teaching assistants"""
        print("\n--- All Teaching Assistants ---")
        ta_list = self.tas.get_all()
        
        if not ta_list:
            print("No teaching assistants found.")
            return
        
        for i, ta in enumerate(ta_list, 1):
            print(f"{i}. ID: {ta.person_id} - {ta.get_info()}")
            print(f"   {ta.get_teaching_info()}")
    
    def _update_ta(self) -> None:
        """Update teaching assistant information"""
        print("\n--- Update Teaching Assistant ---")
        ta_id = input("TA ID: ").strip().upper()
        
        ta = self.tas.find_by_id(ta_id, 'person_id')
        if ta is None:
            print("Error: Teaching Assistant not found!")
            return
        
        print(f"Current info: {ta.get_info()}")
        print("\nLeave blank to keep current value")
        
        name = input(f"Name [{ta.name}]: ").strip()
        if name:
            ta.name = name
        
        email = input(f"Email [{ta.email}]: ").strip()
        if email:
            ta.email = email
        
        assisting = input(f"Assisting Course [{ta.assisting_course}]: ").strip().upper()
        if assisting:
            ta.assisting_course = assisting
        
        print(f"✓ Teaching Assistant updated: {ta.get_info()}")
    
    def _remove_ta(self) -> None:
        """Remove a teaching assistant"""
        print("\n--- Remove Teaching Assistant ---")
        ta_id = input("TA ID: ").strip().upper()
        
        ta = self.tas.find_by_id(ta_id, 'person_id')
        if ta is None:
            print("Error: Teaching Assistant not found!")
            return
        
        confirm = input(f"Remove {ta.name}? (yes/no): ").strip().lower()
        if confirm == "yes":
            self.tas.remove(ta)
            print("✓ Teaching Assistant removed successfully.")
        else:
            print("Removal cancelled.")
    
    def _set_ta_office_hours(self) -> None:
        """Set office hours for a TA"""
        print("\n--- Set Office Hours ---")
        ta_id = input("TA ID: ").strip().upper()
        
        ta = self.tas.find_by_id(ta_id, 'person_id')
        if ta is None:
            print("Error: Teaching Assistant not found!")
            return
        
        hours = input("Office Hours (e.g., Mon/Wed 2-4 PM): ").strip()
        ta.set_office_hours(hours)
        print(f"✓ Office hours set: {hours}")
    
    def course_menu(self) -> None:
        """Course CRUD operations"""
        while True:
            print("\n--- COURSE MANAGEMENT ---")
            print("1. Add Course")
            print("2. List Courses")
            print("3. Update Course")
            print("4. Remove Course")
            print("5. Assign Instructor")
            print("0. Back")
            
            choice = input("\nChoice: ").strip()
            
            if choice == "1":
                self._add_course()
            elif choice == "2":
                self._list_courses()
            elif choice == "3":
                self._update_course()
            elif choice == "4":
                self._remove_course()
            elif choice == "5":
                self._assign_instructor()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def _add_course(self) -> None:
        """Add a new course"""
        print("\n--- Add New Course ---")
        course_code = input("Course Code: ").strip().upper()
        
        if self.courses.find_by_id(course_code, 'course_code') is not None:
            print("Error: Course code already exists!")
            return
        
        course_name = input("Course Name: ").strip()
        
        while True:
            try:
                credits = int(input("Credits: ").strip())
                if credits > 0:
                    break
                print("Credits must be positive.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        while True:
            try:
                max_students = int(input("Max Students: ").strip())
                if max_students > 0:
                    break
                print("Max students must be positive.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        course = Course(course_code, course_name, credits, max_students)
        self.courses.add(course)
        print(f"✓ Course added successfully: {course}")

    def _list_courses(self) -> None:
        """List all courses"""
        print("\n--- All Courses ---")
        course_list = self.courses.get_all()
        
        if not course_list:
            print("No courses found.")
            return
        
        for i, course in enumerate(course_list, 1):
            print(f"{i}. {course}")
            print(f"   Enrolled: {len(course)} / {course.max_students} students")
            if course.instructor_id:
                instructor = self.faculty.find_by_id(course.instructor_id, 'person_id')
                if instructor is not None:
                    print(f"   Instructor: {instructor.name}")
    
    def _update_course(self) -> None:
        """Update course information"""
        print("\n--- Update Course ---")
        course_code = input("Course Code: ").strip().upper()
        
        course = self.courses.find_by_id(course_code, 'course_code')
        if course is None:
            print("Error: Course not found!")
            return
        
        print(f"Current info: {course}")
        print("\nLeave blank to keep current value")
        
        course_name = input(f"Course Name [{course.course_name}]: ").strip()
        if course_name:
            course.course_name = course_name
        
        credits_input = input(f"Credits [{course.credits}]: ").strip()
        if credits_input:
            try:
                credits = int(credits_input)
                if credits > 0:
                    course.credits = credits
            except ValueError:
                print("Invalid input. Keeping current value.")
        
        max_input = input(f"Max Students [{course.max_students}]: ").strip()
        if max_input:
            try:
                max_students = int(max_input)
                if max_students > 0:
                    course.max_students = max_students
            except ValueError:
                print("Invalid input. Keeping current value.")
        
        print(f"✓ Course updated: {course}")
    
    def _remove_course(self) -> None:
        """Remove a course"""
        print("\n--- Remove Course ---")
        course_code = input("Course Code: ").strip().upper()
        
        course = self.courses.find_by_id(course_code, 'course_code')
        if course is None:
            print("Error: Course not found!")
            return
        
        confirm = input(f"Remove {course.course_name}? (yes/no): ").strip().lower()
        if confirm == "yes":
            self.courses.remove(course)
            print("✓ Course removed successfully.")
        else:
            print("Removal cancelled.")
    
    def _assign_instructor(self) -> None:
        """Assign an instructor to a course"""
        print("\n--- Assign Instructor ---")
        
        print("\nAvailable Courses:")
        course_list = self.courses.get_all()
        if not course_list:
            print("No courses available!")
            return
        
        for i, course in enumerate(course_list, 1):
            print(f"{i}. {course.course_code} - {course.course_name}")
        
        course_code = input("\nEnter Course Code (e.g., CS101): ").strip().upper()
        
        course = self.courses.find_by_id(course_code, 'course_code')
        if course is None:
            print(f"\nError: Course '{course_code}' not found!")
            print("Please make sure you're entering the exact course code shown above.")
            return
        
        print(f"✓ Selected Course: {course.course_name}")
        
        print("\nAvailable Faculty:")
        faculty_list = self.faculty.get_all()
        if not faculty_list:
            print("No faculty available!")
            return
        
        for i, fac in enumerate(faculty_list, 1):
            print(f"{i}. {fac.person_id} - {fac.name} ({fac.department})")
        
        faculty_id = input("\nEnter Faculty ID (e.g., F001): ").strip().upper()
        
        faculty = self.faculty.find_by_id(faculty_id, 'person_id')
        if faculty is None:
            print(f"\nError: Faculty '{faculty_id}' not found!")
            print("Please make sure you're entering the exact faculty ID shown above.")
            return
        
        course.instructor_id = faculty_id
        faculty.assign_course(course_code)
        
        print(f"\n✓ SUCCESS! {faculty.name} is now assigned to {course.course_name}")

    def enrollment_menu(self) -> None:
        """Enrollment operations"""
        while True:
            print("\n--- ENROLLMENT MANAGEMENT ---")
            print("1. Enroll Student in Course")
            print("2. List All Enrollments")
            print("3. Set Grade")
            print("4. Drop Enrollment")
            print("0. Back")
            
            choice = input("\nChoice: ").strip()
            
            if choice == "1":
                self._enroll_student()
            elif choice == "2":
                self._list_enrollments()
            elif choice == "3":
                self._set_grade()
            elif choice == "4":
                self._drop_enrollment()
            elif choice == "0":
                break
            else:
                print("Invalid choice. Please try again.")
    
    def _enroll_student(self) -> None:
        """Enroll a student in a course"""
        print("\n--- Enroll Student ---")
        student_id = input("Student ID: ").strip().upper()
        
        student = self.students.find_by_id(student_id, 'person_id')
        if student is None:
            print("Error: Student not found!")
            return
        
        course_code = input("Course Code: ").strip().upper()
        course = self.courses.find_by_id(course_code, 'course_code')
        if course is None:
            print("Error: Course not found!")
            return
        
        if course.is_full():
            print("Error: Course is full!")
            return

        for enrollment in self.enrollments.get_all():
            if enrollment.student_id == student_id and enrollment.course_code == course_code:
                print("Error: Student already enrolled in this course!")
                return
        
        enrollment_id = f"E{len(self.enrollments) + 1:03d}"
        enrollment = Enrollment(enrollment_id, student_id, course_code)
        
        self.enrollments.add(enrollment)
        student.enroll_course(course_code)
        course.enrolled_student_ids.append(student_id)
        
        print(f"✓ Student enrolled successfully: {enrollment}")

    def _list_enrollments(self) -> None:
        """List all enrollments"""
        print("\n--- All Enrollments ---")
        enrollment_list = self.enrollments.get_all()
        
        if not enrollment_list:
            print("No enrollments found.")
            return
        
        for i, enrollment in enumerate(enrollment_list, 1):
            student = self.students.find_by_id(enrollment.student_id, 'person_id')
            course = self.courses.find_by_id(enrollment.course_code, 'course_code')
            
            print(f"{i}. ID: {enrollment.enrollment_id} - {enrollment}")  # ← Add this
            if student is not None:
                print(f"   Student: {student.name}")
            if course is not None:
                print(f"   Course: {course.course_name}")
        
    def _set_grade(self) -> None:
        """Set grade for an enrollment"""
        print("\n--- Set Grade ---")
        enrollment_id = input("Enrollment ID: ").strip().upper()
        
        enrollment = self.enrollments.find_by_id(enrollment_id, 'enrollment_id')
        if enrollment is None:
            print("Error: Enrollment not found!")
            return
        
        while True:
            try:
                grade = float(input("Grade (0.0-4.0): ").strip())
                if 0.0 <= grade <= 4.0:
                    break
                print("Grade must be between 0.0 and 4.0.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        enrollment.set_grade(grade)
        print(f"Grade set: {grade}")
    
    def _drop_enrollment(self) -> None:
        """Drop an enrollment"""
        print("\n--- Drop Enrollment ---")
        enrollment_id = input("Enrollment ID: ").strip().upper()
        
        enrollment = self.enrollments.find_by_id(enrollment_id, 'enrollment_id')
        if enrollment is None:
            print("Error: Enrollment not found!")
            return
        
        confirm = input(f"Drop enrollment {enrollment_id}? (yes/no): ").strip().lower()
        if confirm == "yes":
            enrollment.drop()

            self.enrollments.remove(enrollment)
            
            student = self.students.find_by_id(enrollment.student_id, 'person_id')
            if student is not None:
                student.drop_course(enrollment.course_code)
            
            course = self.courses.find_by_id(enrollment.course_code, 'course_code')
            if course is not None and enrollment.student_id in course.enrolled_student_ids:
                course.enrolled_student_ids.remove(enrollment.student_id)
            
            print("Enrollment dropped successfully.")
        else:
            print("Drop cancelled.")
    
    def demonstrate_polymorphism(self) -> None:
        """Demonstrate polymorphism with heterogeneous list"""
        print("\n" + "="*60)
        print("POLYMORPHISM DEMONSTRATION")
        print("="*60)
        print("Calling get_role() method on different object types:")
        print()
        
        entities: List = []
        
        students = self.students.get_all()
        if students:
            entities.append(students[0])
        
        faculty = self.faculty.get_all()
        if faculty:
            entities.append(faculty[0])
        
        tas = self.tas.get_all()
        if tas:
            entities.append(tas[0])
        
        courses = self.courses.get_all()
        if courses:
            entities.append(courses[0])
        
        enrollments = self.enrollments.get_all()
        if enrollments:
            entities.append(enrollments[0])
        
        for i, entity in enumerate(entities, 1):
            role = entity.get_role()
            print(f"{i}. Type: {type(entity).__name__:20} -> get_role() returns: '{role}'")
        
        print("\n✓ All objects respond to the same method interface!")
        input("\nPress Enter to continue...")
    
    def demonstrate_operator_overloading(self) -> None:
        """Demonstrate operator overloading"""
        print("\n" + "="*60)
        print("OPERATOR OVERLOADING DEMONSTRATION")
        print("="*60)
        
        print("\n1. PERSON COMPARISON (__lt__ for sorting)")
        students = self.students.get_all()
        if len(students) >= 2:
            s1, s2 = students[0], students[1]
            print(f"   {s1.name} < {s2.name}? {s1 < s2}")
            if s1 < s2:
                first_name = s1.name
            else:
                first_name = s2.name
            print(f"   Sorted by name: {first_name} comes first")
        
        print("\n2. STUDENT GPA ADDITION (__add__)")
        if len(students) >= 2:
            s1, s2 = students[0], students[1]
            print(f"   {s1.name} GPA: {s1.gpa}")
            print(f"   {s2.name} GPA: {s2.gpa}")
            total_gpa = s1 + s2
            avg_gpa = total_gpa / 2
            print(f"   Sum of GPAs: {total_gpa}")
            print(f"   Average GPA: {avg_gpa:.2f}")
        
        print("\n3. COURSE LENGTH (__len__)")
        courses = self.courses.get_all()
        if courses:
            course = courses[0]
            print(f"   {course.course_code}: {len(course)} students enrolled")
        
        print("\n4. COURSE CREDITS ADDITION (__add__)")
        if len(courses) >= 2:
            c1, c2 = courses[0], courses[1]
            print(f"   {c1.course_code}: {c1.credits} credits")
            print(f"   {c2.course_code}: {c2.credits} credits")
            total_credits = c1 + c2
            print(f"   Total credits: {total_credits}")
        
        print("\n5. ENROLLMENT EQUALITY (__eq__)")
        enrollments = self.enrollments.get_all()
        if len(enrollments) >= 2:
            e1, e2 = enrollments[0], enrollments[1]
            print(f"   {e1.enrollment_id} == {e2.enrollment_id}? {e1 == e2}")
            print(f"   {e1.enrollment_id} == {e1.enrollment_id}? {e1 == e1}")
        
        print("\n6. COLLECTION OPERATIONS (__len__, __contains__, __add__)")
        print(f"   Students collection length: {len(self.students)}")
        if students:
            print(f"   Contains {students[0].name}? {students[0] in self.students}")
        
        combined = self.students + self.faculty
        print(f"   Combined students + faculty: {len(combined)} total people")
        
        print("\n✓ All operator overloads demonstrated!")
        input("\nPress Enter to continue...")
    
    def demonstrate_array_operations(self) -> None:
        """Demonstrate three array operations"""
        print("\n" + "="*60)
        print("ARRAY OPERATIONS DEMONSTRATION")
        print("="*60)
        
        students = self.students.get_all()
        
        if not students:
            print("No students available for demonstration.")
            input("\nPress Enter to continue...")
            return
        
        print("\n1. ARRAY APPEND OPERATION")
        print(f"   Current student count: {len(students)}")
        temp_student = Student("TEMP", "Temporary Student", "temp@university.edu", 1, 3.0)
        students.append(temp_student)
        print(f"   After appending: {len(students)} students")
        print(f"   Last student: {students[-1].name}")
        students.remove(temp_student)  # Clean up
        
        print("\n2. ARRAY REMOVE OPERATION")
        if len(students) > 0:
            original_names = []
            for s in students:
                original_names.append(s.name)
            print(f"   Original list: {original_names}")
            
            removed = students[0]
            print(f"   Removing: {removed.name}")
            students_copy = students.copy()
            students_copy.remove(removed)
            
            updated_names = []
            for s in students_copy:
                updated_names.append(s.name)
            print(f"   After removal: {updated_names}")
        
        print("\n3. ARRAY SEARCH OPERATION")
        if students:
            search_name = students[0].name
            print(f"   Searching for: {search_name}")
            found = None
            for student in students:
                if student.name == search_name:
                    found = student
                    break
            if found:
                print(f"   Found: {found.get_info()}")
        
        print("\n✓ Array operations demonstrated!")
        input("\nPress Enter to continue...")
    
    def demonstrate_array_algorithm(self) -> None:
        """Demonstrate array algorithm (imperative bubble sort)"""
        print("\n" + "="*60)
        print("ARRAY ALGORITHM DEMONSTRATION")
        print("="*60)
        print("Imperative Bubble Sort by GPA (Descending)")
        print()
        
        students = self.students.get_all()
        
        if len(students) < 2:
            print("Need at least 2 students for sorting demonstration.")
            input("\nPress Enter to continue...")
            return
        
        students_to_sort = students.copy()
        
        print("BEFORE SORTING:")
        for i in range(len(students_to_sort)):
            student = students_to_sort[i]
            print(f"   {i+1}. {student.name}: GPA {student.gpa}")
        
        n = len(students_to_sort)
        swaps = 0
        
        print("\nSORTING PROCESS:")
        for i in range(n):
            for j in range(0, n - i - 1):
                # Compare GPAs (descending order)
                if students_to_sort[j].gpa < students_to_sort[j + 1].gpa:
                    # Swap
                    temp = students_to_sort[j]
                    students_to_sort[j] = students_to_sort[j + 1]
                    students_to_sort[j + 1] = temp
                    swaps = swaps + 1
                    print(f"   Swap: {students_to_sort[j+1].name} <-> {students_to_sort[j].name}")
        
        print(f"\nTotal swaps: {swaps}")
        
        print("\nAFTER SORTING (by GPA descending):")
        for i in range(len(students_to_sort)):
            student = students_to_sort[i]
            print(f"   {i+1}. {student.name}: GPA {student.gpa}")
        
        print("\n✓ Imperative bubble sort algorithm demonstrated!")
        input("\nPress Enter to continue...")
    
    def run(self) -> None:
        """Main application loop"""
        print("\n" + "="*60)
        print("WELCOME TO ACADEMIC MANAGEMENT SYSTEM")
        print("="*60)
        
        while True:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                self.student_menu()
            elif choice == "2":
                self.faculty_menu()
            elif choice == "3":
                self.ta_menu()
            elif choice == "4":
                self.course_menu()
            elif choice == "5":
                self.enrollment_menu()
            elif choice == "6":
                self.demonstrate_polymorphism()
            elif choice == "7":
                self.demonstrate_operator_overloading()
            elif choice == "8":
                self.demonstrate_array_operations()
            elif choice == "9":
                self.demonstrate_array_algorithm()
            elif choice == "0":
                print("\nThank you for using Academic Management System!")
                break
            else:
                print("\nInvalid choice. Please try again.")


def main():
    """Entry point"""
    system = AcademicSystem()
    system.run()


if __name__ == "__main__":
    main()