"""
Module: Application Logic & Orchestration (controller.py)
Purpose: Bridges the Model and View layers and manages application flow.

Description:
    This module acts as the 'Controller' in the Hybrid MVC architecture.
    It serves as the central orchestrator of the application, managing
    global state, navigation, and data integrity.

    Responsibilities:
    1. Navigation Control: Functions (e.g., `show_home`, `show_course_list`)
       that determine which View function to render next.
    2. Data Validation: Functions (e.g., `validate_and_create_course`) that
       receive user input from Views, sanitize it, and interact with the
       Model layer to update or retrieve data.
    3. Startup/Shutdown: Manages the initialization of the root Tkinter
       window and ensures data is safely pickled (saved) upon exit.
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
import os
from typing import List, Dict, Callable
from models import Course, Student, DATA_DIR
import views

#  Global State
root: tk.Tk = None
courses: List[Course] = []
current_course: Course = None
current_student: Student = None


#  Startup / Shutdown


def run():
    """Initializes the application, loads data, and starts the main loop."""
    global root
    root = tk.Tk()
    root.title("MVC Course Manager")
    root.geometry("800x600")

    load_data()

    root.protocol("WM_DELETE_WINDOW", shutdown)

    menubar = tk.Menu(root)
    root.config(menu=menubar)
    menubar.add_command(label="Exit & Save", command=shutdown)
    show_home()
    root.mainloop()


def load_data():
    """Loads all course binary files from the data directory."""
    global courses
    max_id = 0
    courses = []
    if os.path.exists(DATA_DIR):
        for filename in os.listdir(DATA_DIR):
            if filename.endswith(".pkl"):
                filepath = os.path.join(DATA_DIR, filename)
                try:
                    course = Course.load_from_file(filepath)
                    if students := course.list_of_students:
                        course_max_id = max(student.student_id for student in students)
                        if course_max_id > max_id:
                            max_id = course_max_id
                    courses.append(course)
                except Exception as e:
                    print(f"Failed to load {filename}: {e}")
    Student.set_counter(max_id + 1)


def shutdown():
    """Saves all data and closes the application."""
    for course in courses:
        course.save_to_file()
    root.destroy()


#  Navigation & View Management


def show_home():
    """Displays the home screen."""
    callbacks = {"add_course": show_add_course_form, "view_courses": show_course_list}
    views.show_home_view(root, callbacks)


def show_add_course_form():
    """Displays the form to add a new course."""
    callbacks = {"submit": validate_and_create_course, "back": show_home}
    views.show_add_course_view(root, callbacks)


def show_course_list():
    """Displays the list of available courses."""
    callbacks = {
        "select_course": handle_select_course,
        "back": show_home,
    }
    if not courses:
        # Prompt user to create a course if none exist
        if messagebox.askyesno(
            "Create a new course",
            "No courses have been added yet. \nWould you like to create a course?",
        ):

            show_add_course_form()
    else:
        views.show_course_list_view(root, courses, callbacks)


def show_course_info():
    """Displays details for the currently selected course."""
    if not current_course:
        return
    callbacks = {"view_students": show_student_list, "back": show_course_list}
    views.show_course_info_view(root, current_course, callbacks)


def show_student_list():
    """Displays the list of students for the current course."""
    if not current_course:
        simpledialog.Dialog.cancel("Please select a course")
        return
    if not current_course.list_of_students:
        # Prompt to add a student if the list is empty
        if messagebox.askyesno(
            "Create a new student",
            "No students have been added yet. \nWould you like to create a new student?",
        ):
            show_add_student_form()
            return
        else:
            show_course_info()
            return
    callbacks = {
        "add_student": show_add_student_form,
        "select_student": handle_select_student,
        "back": show_course_info,
    }
    views.show_student_list_view(root, current_course, callbacks)


def show_add_student_form():
    """Displays the form to add a new student."""
    callbacks = {"submit": vallidate_and_create_student, "back": show_course_info}
    views.show_add_student_form_view(root, callbacks)


def show_student_detail():
    """Displays details for the currently selected student."""
    if not current_student:
        return
    callbacks = {
        "back": show_student_list,
        "select_assessment": handle_select_assessment,
    }

    views.show_student_detail_view(root, current_course, current_student, callbacks)


#  Business Logic & Event Handlers


def validate_and_create_course(
    course_data: Dict[str, str],
    assessments_data: List[tuple[str, str, str]],
):
    """
    Validates form input and creates a Course object if all rules are met,
    including unique Assessment IDs and a 100% total weight.
    """
    try:
        course_number = course_data.get("Course Number", "").strip()
        title = course_data.get("Title", "").strip()
        revision = course_data.get("Revision", "").strip()
        professor = course_data.get("Professor Name", "").strip()

        if not course_number or not title or not professor:
            raise ValueError(
                "All basic course fields (Number, Title, Professor) must be filled."
            )

        if not assessments_data:
            raise ValueError("You must add at least one assessment.")

        schedule = []
        total_weight = 0.0
        seen_ids = set()

        for a_id, a_name, a_weight_str in assessments_data:
            a_id = a_id.strip()
            a_name = a_name.strip()
            a_weight_str = a_weight_str.strip()

            if not a_id or not a_name or not a_weight_str:
                raise ValueError(
                    "All assessment fields (ID, Name, Weight) must be filled out."
                )

            if a_id in seen_ids:
                raise ValueError(
                    f"Duplicate Assessment ID found: '{a_id}'. Each ID must be unique."
                )
            seen_ids.add(a_id)

            try:
                weight_val = float(a_weight_str)
            except ValueError:
                raise ValueError(f"The weight for '{a_name}' must be a valid number.")

            if weight_val <= 0:
                raise ValueError(
                    f"The weight for '{a_name}' must be greater than zero."
                )

            schedule.append((a_id, a_name, weight_val))
            total_weight += weight_val

        if abs(total_weight - 100.0) > 0.01:
            raise ValueError(
                f"Total weight must be exactly 100%. Current total: {total_weight}%"
            )

        new_course = Course(
            course_number=course_number,
            title=title,
            professor_name=professor,
        )
        if revision and revision.isdigit():
            new_course.rev_number = int(revision)

        for course in courses:
            if course.course_name == new_course.course_name:
                raise ValueError(f"{new_course.course_name} allready exists!!")
        new_course.assessment_schedule = schedule
        courses.append(new_course)

        new_course.save_to_file()

        messagebox.showinfo(
            "Success", f"Course '{course_number}' created successfully."
        )

        show_course_list()

    except ValueError as e:
        messagebox.showwarning("Validation Error", str(e))
    except Exception as e:
        messagebox.showerror("System Error", f"An unexpected error occurred: {e}")


def vallidate_and_create_student(student_data):
    """Validates student input and adds the student to the course."""
    try:
        name = student_data.get("Name", "").strip()
        tutor = student_data.get("Tutor", "").strip()

        if not name or not tutor:
            raise ValueError("Name and Tutor are required fields")

        current_course.add_student(name, tutor)
        current_course.save_to_file()
        show_student_list()

    except ValueError as e:
        messagebox.showwarning("Validation error:", str(e))


def validate_and_update_mark(data):
    """Validates the mark input and updates the student's record."""
    try:
        mark_str = data.get("mark")
        if not mark_str.isnumeric():
            raise ValueError("Mark must be a number")
        mark = float(mark_str)
        if mark < 0 or mark > 100:
            raise ValueError("Mark must be a number between 0 and 100")
        current_student.update_assessment_score(data.get("id"), mark)
        show_student_detail()
    except ValueError as e:
        messagebox.showwarning("Validation error:", str(e))


def handle_select_course(index: int):
    """Sets the current course based on selection index."""
    global current_course
    current_course = courses[index]
    show_course_info()


def handle_select_student(index: int):
    """Sets the current student based on selection index."""
    global current_student
    current_student = current_course.list_of_students[index]
    show_student_detail()


def handle_select_assessment(a_idx):
    """Prepares data for updating a specific assessment."""
    assessment = current_student.assessment_records[a_idx]
    assessment_dict = {}
    assessment_dict["id"] = assessment[0]
    assessment_dict["name"] = assessment[1]
    assessment_dict["mark"] = assessment[2]
    callbacks = {"submit": validate_and_update_mark, "back": show_student_detail}
    views.show_update_mark_view(root, assessment_dict, callbacks)


# DEBBUG


if __name__ == "__main__":
    run()
