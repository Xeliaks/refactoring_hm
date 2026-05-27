# utils.py - Helper utilities
# Various helper functions for the student management system
import datetime
import os

# Grade thresholds
GRADE_A = 90
GRADE_B = 80
GRADE_C = 70
GRADE_D = 60

# GPA conversion (divide numeric average by this to get 4.0 scale)
GPA_SCALE = 25.0

# Scholarship criteria
SCHOLARSHIP_MIN_GRADE = 85
SCHOLARSHIP_MIN_ATTENDANCE = 35

# Attendance
TOTAL_CLASSES = 40
MIN_ATTENDANCE_PCT = 75

# Report formatting
REPORT_LINE_WIDTH = 60


# Format a student name for display
def format_name(name, uppercase_last=False):
    parts = name.split()
    if len(parts) == 2:
        last = parts[1].upper() if uppercase_last else parts[1]
        return f"{last}, {parts[0]}"
    elif len(parts) == 3:
        last = parts[2].upper() if uppercase_last else parts[2]
        return f"{last}, {parts[0]} {parts[1]}"
    return name


# Format a student name for reports (last name uppercased)
def format_name_for_report(name):
    return format_name(name, uppercase_last=True)


def validate_email(email):
    if email is None:
        return False
    if "@" not in email:
        return False
    if "." not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2:
        return False
    if len(parts[0]) == 0:
        return False
    if len(parts[1]) == 0:
        return False
    return True


def validate_phone(phone):
    if phone is None:
        return False
    digits = ""
    for ch in phone:
        if ch.isdigit():
            digits += ch
    if len(digits) < 10 or len(digits) > 15:
        return False
    return True


# Calculate letter grade from numeric average
def get_letter_grade(avg):
    if avg >= GRADE_A:
        return "A"
    elif avg >= GRADE_B:
        return "B"
    elif avg >= GRADE_C:
        return "C"
    elif avg >= GRADE_D:
        return "D"
    else:
        return "F"


def get_current_semester():
    month = datetime.datetime.now().month
    if month >= 1 and month <= 5:
        return "Spring"
    elif month >= 6 and month <= 8:
        return "Summer"
    else:
        return "Fall"


def _now_str():
    """Return the current datetime as a formatted string."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def log_action(action, details):
    print(f"[{_now_str()}] {action}: {details}")
