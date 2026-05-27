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
        d = {}
        d["name"] = self.name
        d["student_id"] = self.student_id
        d["email"] = self.email
        d["grades"] = self.grades
        d["attendance_count"] = self.attendance_count
        d["year"] = self.year
        d["major"] = self.major
        d["phone"] = self.phone
        d["address"] = self.address
        d["emergency_contact"] = self.emergency_contact
        d["enrollment_date"] = self.enrollment_date
        d["is_international"] = self.is_international
        d["final_grade"] = self.final_grade
        d["gpa"] = self.gpa
        d["warning"] = self.warning
        d["status"] = self.status
        return d
