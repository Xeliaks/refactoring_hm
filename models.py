# models.py - Student data models
# This file contains all the data structures for the system

class Student:
    def __init__(self, name, student_id, email, grades, attendance_count,
                 year, major, phone, address, emergency_contact,
                 enrollment_date, is_international):
        self.name = name
        self.student_id = student_id
        self.email = email
        self.grades = grades
        self.attendance_count = attendance_count
        self.year = year
        self.major = major
        self.phone = phone
        self.address = address
        self.emergency_contact = emergency_contact
        self.enrollment_date = enrollment_date
        self.is_international = is_international
        self.final_grade = None
        self.gpa = None
        self.warning = False
        self.status = "active"
        self.notes = []
        self.scholarship_eligible = False

    def to_string(self):
        return self.name + " (" + str(self.student_id) + ")"

    def to_dict(self):
        return {
            "name": self.name,
            "student_id": self.student_id,
            "email": self.email,
            "grades": self.grades,
            "attendance_count": self.attendance_count,
            "year": self.year,
            "major": self.major,
            "phone": self.phone,
            "address": self.address,
            "emergency_contact": self.emergency_contact,
            "enrollment_date": self.enrollment_date,
            "is_international": self.is_international,
            "final_grade": self.final_grade,
            "gpa": self.gpa,
            "warning": self.warning,
            "status": self.status,
        }
