"""
Module: Presentation Layer (views.py)
Purpose: Defines the Graphical User Interface (GUI) components.

Description:
    This module implements the 'View' component of the MVC architecture
    using the Tkinter library. Unlike standard OOP GUI structures, this
    module utilizes a procedural approach where each view is a distinct
    function responsible for rendering a specific screen (e.g., Home,
    Course List, Student Details).

    Key Features:
    - Decoupling: These functions do not handle logic. They accept a
      `callbacks` dictionary from the Controller, which links UI events
      (like button clicks) to the appropriate business logic handlers.
    - Dynamic Rendering: Includes logic for dynamic form generation,
      such as adding variable rows for assessment schedules.
"""

import tkinter as tk
from tkinter import ttk
from models import Course, Student
from typing import List, Any, Dict, Callable


def clear_window(root: tk.Tk):
    """Clears all widgets from the root window."""
    for widget in root.winfo_children():
        if not isinstance(widget, tk.Menu):
            widget.destroy()


def show_home_view(root: tk.Tk, callbacks: Dict[str, Callable]):
    """Draws the home dashboard."""
    clear_window(root)
    tk.Label(root, text="University Course System", font=("Arial", 20)).pack(pady=20)

    tk.Button(root, text="Add New Course", command=callbacks.get("add_course")).pack(
        pady=10
    )

    tk.Button(
        root, text="View Course List", command=callbacks.get("view_courses")
    ).pack(pady=10)


def show_add_course_view(root: tk.Tk, callbacks: Dict[str, Callable]):
    """Draws the form to add a new course with dynamic assessment rows."""
    clear_window(root)
    tk.Label(root, text="Add New Course", font=("Arial", 16)).pack(pady=10)
    entries = {}
    fields = ["Course Number", "Title", "Revision", "Professor Name"]
    for field in fields:
        row = tk.Frame(root)
        row.pack(pady=5)
        tk.Label(row, text=field, width=15).pack(side=tk.LEFT)
        entry = tk.Entry(row)
        entry.pack(side=tk.LEFT)
        entries[field] = entry

    tk.Label(root, text="Assessment Schedule", font=("Arial", 14)).pack(pady=10)

    assessments_container = tk.Frame(root)
    assessments_container.pack(pady=5)

    assessment_rows = []

    def add_assessment_row():
        """Creates a new row of ID, Name, and Weight entry fields."""
        row_frame = tk.Frame(assessments_container)
        row_frame.pack(pady=2)

        tk.Label(row_frame, text="ID:").pack(side=tk.LEFT)
        id_entry = tk.Entry(row_frame, width=5)
        id_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(row_frame, text="Name:").pack(side=tk.LEFT)
        name_entry = tk.Entry(row_frame, width=15)
        name_entry.pack(side=tk.LEFT, padx=5)

        tk.Label(row_frame, text="Weight (%):").pack(side=tk.LEFT)
        weight_entry = tk.Entry(row_frame, width=5)
        weight_entry.pack(side=tk.LEFT, padx=5)

        row_data = {
            "frame": row_frame,
            "id": id_entry,
            "name": name_entry,
            "weight": weight_entry,
        }

        assessment_rows.append(row_data)

        def delete_row():
            """Destroys this specific row's UI and removes it from the tracking list."""
            row_frame.destroy()
            assessment_rows.remove(row_data)

        tk.Button(row_frame, text="X", fg="red", command=delete_row).pack(
            side=tk.LEFT, padx=5
        )

    add_assessment_row()

    tk.Button(root, text="+ Add Another Assessment", command=add_assessment_row).pack(
        pady=5
    )

    def on_submit():
        course_data = {k: v.get() for k, v in entries.items()}

        assessments_data = []
        for row in assessment_rows:
            a_id = row["id"].get()
            a_name = row["name"].get()
            a_weight = row["weight"].get()

            if a_id or a_name or a_weight:
                assessments_data.append((a_id, a_name, a_weight))

        callbacks["submit"](course_data, assessments_data)

    tk.Button(root, text="Submit", command=on_submit).pack(pady=20)
    tk.Button(root, text="Back", command=callbacks.get("back")).pack(pady=5)


def show_course_list_view(
    root: tk.Tk, courses: List[Course], callbacks: Dict[str, Callable]
):
    """Displays the list of courses."""
    clear_window(root)
    tk.Label(root, text="Available Courses", font=("Arial", 16)).pack(pady=10)
    tk.Label(
        root,
        text="Click any  course in the list to see course details",
        font=("Arial", 12),
    ).pack(pady=10)

    course_list_frame = tk.Frame()
    course_list_frame.pack(pady=5, fill="x", padx=20)

    columns = ["course", "creation_date", "professor"]
    course_list_table = ttk.Treeview(
        course_list_frame,
        columns=columns,
        show="headings",
        height=8,
        selectmode="browse",
    )

    course_list_table.heading("course", text="Course")
    course_list_table.heading("creation_date", text="Creation date")
    course_list_table.heading("professor", text="Professor")

    course_list_table.column("course", width=100, anchor="w")
    course_list_table.column("creation_date", width=100, anchor="center")
    course_list_table.column("professor", width=100, anchor="center")

    for course in courses:
        course_list_table.insert(
            "",
            tk.END,
            values=(
                course.course_name,
                course.date_initial_offering,
                course.professor_name,
            ),
        )

    course_list_table.pack(side="left", fill="x", expand=True)

    def on_select(event):
        selection = course_list_table.selection()
        if selection and callbacks.get("select_course"):
            item_id = selection[0]
            course_index = course_list_table.index(item_id)
            callbacks["select_course"](course_index)

    course_list_table.bind("<<TreeviewSelect>>", on_select)
    tk.Button(root, text="Back", command=callbacks.get("back")).pack(pady=10)


def show_course_info_view(root: tk.Tk, course: Course, callbacks: Dict[str, Callable]):
    """Displays specific course details."""
    clear_window(root)
    course_info_frame = tk.Frame(root)
    course_info_frame.pack()
    details = [
        ("Course Name:", course.title),
        ("Course ID", course.course_number),
        ("Revision:", course.rev_number),
        ("Date of creation", course.date_initial_offering),
        ("Professor:", course.professor_name),
    ]
    for row_index, (label_text, value_text) in enumerate(details):
        lbl = tk.Label(
            course_info_frame, text=label_text, font=("Arial", 12, "bold"), fg="#333"
        )
        lbl.grid(row=row_index, column=0, sticky="e", padx=10, pady=5)

        val = tk.Label(
            course_info_frame, text=value_text, font=("Arial", 12), fg="#000"
        )
        val.grid(row=row_index, column=1, sticky="w", padx=10, pady=5)

    assessments_frame = tk.Frame(root)
    assessments_frame.pack(pady=15, padx=20, fill="x")

    tk.Label(
        assessments_frame, text="Schedule of assessments", font=("Arial", 12, "bold")
    ).pack(pady=2)

    if course.assessment_schedule:

        columns = ["id", "name", "weight"]
        tree = ttk.Treeview(
            assessments_frame,
            columns=columns,
            show="headings",
            height=5,
            selectmode="none",
        )

        tree.heading("id", text="Assessment ID")
        tree.heading("name", text="Assessment name")
        tree.heading("weight", text="Assessment weight (%)")

        tree.column("id", width=100, anchor="w")
        tree.column("name", width=200, anchor="center")
        tree.column("weight", width=100, anchor="center")

        for a_id, a_name, a_weight in course.assessment_schedule:
            tree.insert("", tk.END, values=(a_id, a_name, a_weight))

        tree.pack()
    else:
        tk.label(text="No assessements in the schedule").pack(pady=10)
    tk.Button(
        root, text="View/Add Students", command=callbacks.get("view_students")
    ).pack(pady=10)
    tk.Button(root, text="Back to List", command=callbacks.get("back")).pack(pady=5)


def show_student_list_view(root: tk.Tk, course: Course, callbacks: Dict[str, Callable]):
    """Displays students in a course."""
    clear_window(root)
    tk.Label(
        root, text=f"Student List ({course.course_name})", font=("Arial", 16)
    ).pack(pady=10)

    tk.Button(root, text="Add Student", command=callbacks.get("add_student")).pack(
        pady=5
    )

    tk.Label(
        root, text="Click on any student in the list to see details", font=("Arial", 12)
    ).pack(pady=10)

    students_list_frame = tk.Frame(root)
    students_list_frame.pack(pady=10, padx=10, fill="x")

    columns = ("id", "creation_date", "name", "grade")

    students_list_table = ttk.Treeview(
        students_list_frame, columns=columns, show="headings", selectmode="browse"
    )

    students_list_table.heading("id", text="Student ID")
    students_list_table.heading("creation_date", text="Creation date")
    students_list_table.heading("name", text="Student name")
    students_list_table.heading("grade", text="Grade")

    students_list_table.column("id", width=100, anchor="w")
    students_list_table.column("creation_date", width=100, anchor="w")
    students_list_table.column("name", width=100, anchor="center")
    students_list_table.column("grade", width=100, anchor="center")

    for student in course.list_of_students:
        students_list_table.insert(
            "",
            tk.END,
            values=(
                student.student_id,
                student.start_date,
                student.name,
                student.final_grade,
            ),
        )
    students_list_table.pack(fill="x", expand=True)

    def on_select(event):
        selection = students_list_table.selection()
        if selection and callbacks.get("select_student"):
            item_id = selection[0]
            student_id = students_list_table.index(item_id)
            callbacks["select_student"](student_id)

    students_list_table.bind("<<TreeviewSelect>>", on_select)
    tk.Button(root, text="Back to Course", command=callbacks.get("back")).pack(pady=10)


def show_student_detail_view(
    root: tk.Tk,
    course: Course,
    student: Student,
    callbacks: Dict[str, Callable],
):
    """Displays student details and assessments."""
    clear_window(root)
    course_info_frame = tk.Frame(root)
    course_info_frame.pack()
    details = [
        ("Student name:", student.name),
        ("Course name", course.course_name),
        ("Enrolment date:", student.start_date),
        ("Weighted grade", student.final_grade),
        ("Tutor:", student.tutor_name),
    ]
    for row_index, (label_text, value_text) in enumerate(details):
        lbl = tk.Label(
            course_info_frame, text=label_text, font=("Arial", 12, "bold"), fg="#333"
        )
        lbl.grid(row=row_index, column=0, sticky="e", padx=10, pady=5)

        val = tk.Label(
            course_info_frame, text=value_text, font=("Arial", 12), fg="#000"
        )
        val.grid(row=row_index, column=1, sticky="w", padx=10, pady=5)
    tk.Label(root, font=("Arial", 12), justify=tk.LEFT).pack(pady=10)

    grades_table_frame = tk.Frame(root)
    tk.Label(grades_table_frame, text="Please select assessment to update mark").pack()
    grades_table_frame.pack(pady=10, padx=20, fill="x")

    columns = ("assessment", "weight", "grade")

    grades_table = ttk.Treeview(
        grades_table_frame, columns=columns, selectmode="browse", show="headings"
    )

    grades_table.heading("assessment", text="Assessment name")
    grades_table.heading("weight", text="Assessment weight")
    grades_table.heading("grade", text="Grade")

    grades_table.column("assessment", width="100", anchor="center")
    grades_table.column("weight", width="100", anchor="center")
    grades_table.column("grade", width="100", anchor="center")

    assessment_schedule = course.assessment_schedule
    for i, (_, _, a_mark) in enumerate(student.assessment_records):
        grades_table.insert(
            "",
            tk.END,
            values=(
                assessment_schedule[i][1],
                f"{assessment_schedule[i][2]}%",
                a_mark,
            ),
        )

    grades_table.pack(fill="x", expand=True)

    def on_select(event):
        selection = grades_table.selection()
        if selection and callbacks.get("select_assessment"):
            item_id = selection[0]
            row_idx = grades_table.index(item_id)
            callbacks["select_assessment"](row_idx)

    grades_table.bind("<<TreeviewSelect>>", on_select)

    tk.Button(root, text="Back to Students", command=callbacks.get("back")).pack(
        pady=10
    )


def show_update_mark_view(
    root: tk.Tk, assessment: Dict, callbacks: Dict[str, Callable]
):
    """Displays the form to update a specific assessment mark."""
    clear_window(root)
    upadte_data = {"id": assessment.get("id")}
    tk.Label(
        root, text=f"Update Assessment {assessment.get("id")}-{assessment.get("name")}"
    ).pack(pady=10)
    tk.Label(root, text=f"Current mark: {assessment.get("mark")}").pack(pady=5)
    row = tk.Frame(root)
    row.pack(pady=5)
    tk.Label(row, text="New mark", width=15).pack(side=tk.LEFT)
    mark_entry = tk.Entry(row)
    mark_entry.pack(side=tk.LEFT)

    def on_submit():
        """Handles the submit button click."""
        new_mark = mark_entry.get()
        if new_mark and callbacks.get("submit"):
            upadte_data["mark"] = new_mark
            callbacks.get("submit")(upadte_data)

    tk.Button(text="submit", command=on_submit).pack(pady=10)
    tk.Button(text="back", command=callbacks.get("back")).pack(pady=10)


def show_add_student_form_view(root: tk.Tk, callbacks: Dict[str, Callable]):
    """Displays the form to add a new student."""
    clear_window(root)
    tk.Label(root, text="Add New Student", font=("Arial", 16)).pack(pady=10)

    entries = {}
    fields = ["Name", "Tutor"]
    # Create input fields dynamically
    for field in fields:
        row = tk.Frame(root)
        row.pack(pady=5)
        tk.Label(row, text=field, width=15).pack(side=tk.LEFT)
        entry = tk.Entry(row)
        entry.pack(side=tk.LEFT)
        entries[field] = entry

    def on_submit():
        """Handles the submit button click."""
        student_data = {k: v.get() for k, v in entries.items()}
        callbacks.get("submit")(student_data)

    tk.Button(root, text="Submit", command=on_submit).pack(pady=5)
    tk.Button(root, text="Return", command=callbacks.get("back")).pack(pady=5)
