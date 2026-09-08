"""
Module: Data Persistence Layer (models.py)
Purpose: Defines the data structures and handles object serialization.

Description:
    This module implements the 'Model' component of the MVC architecture.
    It contains the class definitions that represent the real-world entities
    of the system:

    1. Student: Represents an individual enrollee, managing their personal
       details, unique ID generation, and specific assessment records.
    2. Course: Represents a course offering, acting as a container for
       students and defining the master assessment schedule (weights/rules).

    Data Persistence:
    This module handles the saving and loading of application state using
    the `pickle` library. Each Course object (and its enrolled students)
    is serialized into a binary .pkl file within the 'course_data' directory.
"""

import pickle
import os
from datetime import datetime
from typing import List, Tuple, Optional

# Directory to store binary files
DATA_DIR = "course_data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)


class Student:
    """
    Represents a student enrolled in a course.
    """

    _id_counter = 1000

    def __init__(self, name: str, tutor_name: str):
        """
        Initializes a new Student.

        Args:
            name (str): The student's full name.
            tutor_name (str): The name of the tutor.
        """
        self._name = name
        self._tutor_name = tutor_name
        self._start_date = datetime.now()
        self._assessment_records: List[Tuple[int, float, float]] = (
            []
        )  # (number/id, weight, mark)

        self._student_id = Student._id_counter
        Student._id_counter += 1

    @classmethod
    def set_counter(cls, value):
        cls._id_counter = value

    @property
    def name(self) -> str:
        """Public getter for name."""
        return self._name

    @name.setter
    def name(self, value: str):
        """Public setter for name."""
        self._name = value

    @property
    def student_id(self) -> int:
        """Protected getter for student_id (read-only)."""
        return self._student_id

    @property
    def start_date(self) -> datetime:
        """Protected getter for start_date (read-only)."""
        return self._start_date

    @property
    def tutor_name(self) -> str:
        """Public getter for tutor_name."""
        return self._tutor_name

    @tutor_name.setter
    def tutor_name(self, value: str):
        """Public setter for tutor_name."""
        self._tutor_name = value

    @property
    def assessment_records(self) -> List[Tuple[int, float, float]]:
        """Protected getter for assessment_records (read-only list access)."""
        return self._assessment_records

    @property
    def final_grade(self):
        """Calculates the weighted final grade."""
        final_grade = 0
        # Sum weighted marks
        for a in self._assessment_records:
            final_grade += a[1] * (a[2] / 100)
        return final_grade

    def update_assessment_score(self, assessment_id: int, new_mark: float):
        """
        Updates the score for a specific assessment.

        Args:
            assessment_id (int): The ID of the assessment to update.
            new_mark (float): The score achieved.
        """
        for i, record in enumerate(self._assessment_records):
            a_id, weight, _ = record
            if a_id == assessment_id:
                self._assessment_records[i] = (a_id, weight, new_mark)
                break


class Course:
    """
    Represents a Course containing students and assessment logic.
    """

    def __init__(self, course_number: str, title: str, professor_name: str):
        """
        Initializes a new Course.
        """
        self._course_number = course_number
        self.title = title
        self._rev_number = 1
        self._date_initial_offering = datetime.now()
        self.professor_name = professor_name

        self._assessment_schedule: List[Tuple[int, str, float]] = []
        self._list_of_students: List[Student] = []

    @property
    def course_name(self):
        """Returns the formatted course name."""
        return f"{self.course_number}_{self.title}_rev{self.rev_number}"

    @property
    def course_number(self) -> str:
        """Protected getter for course_number."""
        return self._course_number

    @course_number.setter
    def course_number(self, value: str):
        """Protected setter for course_number."""
        self._course_number = value

    @property
    def date_initial_offering(self):
        """Returns the creation date of the course."""
        return self._date_initial_offering

    @property
    def rev_number(self) -> int:
        """Protected getter for rev_number."""
        return self._rev_number

    @rev_number.setter
    def rev_number(self, value: int):
        """Protected setter for rev_number."""
        self._rev_number = value

    @property
    def assessment_schedule(self) -> List[Tuple[int, str, float]]:
        """Protected getter for assessment_schedule."""
        return self._assessment_schedule

    @assessment_schedule.setter
    def assessment_schedule(self, schedule: List[Tuple[int, str, float]]):
        """Protected independent setter for assessment_schedule."""
        # TODO: Confirm if valiations are required.
        self._assessment_schedule = schedule

    @property
    def list_of_students(self) -> List[Student]:
        """Protected getter for list_of_students."""
        return self._list_of_students

    @list_of_students.setter
    def list_of_students(self, students: List[Student]):
        """Protected independent setter for list_of_students."""
        self._list_of_students = students

    def add_student(self, name: str, tutor_name: str):
        """
        Instantiates a new Student object and populates assessment records.

        Args:
            name (str): Student name.
            tutor_name (str): Tutor name.
        """
        new_student = Student(name, tutor_name)

        records = []
        # Initialize assessment records with 0.0 mark
        for item in self._assessment_schedule:
            a_id, _, weight = item
            records.append((a_id, weight, 0.0))

        new_student._assessment_records = records
        self._list_of_students.append(new_student)

    def save_to_file(self):
        """
        Dumps the instance via pickle to a unique binary file.
        Filename format: course_{course_number}.pkl
        """
        filename = f"course_{self.course_name}.pkl"
        filepath = os.path.join(DATA_DIR, filename)
        try:
            with open(filepath, "wb") as f:
                pickle.dump(self, f)
        except IOError as e:
            print(f"Error saving course {self._course_number}: {e}")

    @classmethod
    def load_from_file(cls, filepath: str) -> "Course":
        """
        Reconstructs the Course object from a binary file.

        Args:
            filepath (str): Path to the pickle file.

        Returns:
            Course: The loaded course object.
        """
        try:
            print("loading", filepath)
            with open(filepath, "rb") as f:
                return pickle.load(f)
        except (IOError, pickle.PickleError) as e:
            print(f"Error loading file {filepath}: {e}")
            raise
