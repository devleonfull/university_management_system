# University Course System

A Python-based management system focused on students, courses, and assessments. The application features a desktop graphical user interface built with the Tkinter library. To ensure clean, maintainable code, the project is architected using a Hybrid Model-View-Controller (MVC) design pattern that separates data persistence, user interface rendering, and application logic.

## Core Features

* Add a new course and its corresponding assessments.
* Store the information of courses added.
* Show all courses at the start of the system.
* Select a specific course and add students to it.
* View the list of students in a course.
* Input assessment results for students by course.
* Calculate final grades for students by course.
* Permanent storage of data added to the system.
* Shut down button to exit the system and save data.

## System Architecture

The software architecture separates the program into three well-defined layers to prevent highly coupled code.

* **Entry Point (`main.py`):** Bootstraps the application. It performs no business logic itself; instead, it immediately delegates control to the controller module to initialize the application loop, load data, and render the User Interface.
* **Controller (`controller.py`):** Bridges the Model and View layers and manages application flow. It serves as the central orchestrator of the application, managing global state, navigation, and data integrity. It includes navigation controllers to initialize views and validation controllers to interact with the data models.
* **Model (`models.py`):** Defines the data structures and handles object serialization. It contains the class definitions (`Student` and `Course`) that represent the real-world entities of the system. The model leaves data logic exclusively encapsulated within its classes.
* **View (`views.py`):** Defines the Graphical User Interface (GUI) components. It utilizes a procedural approach where each view is a distinct function responsible for rendering a specific screen. These functions do not handle logic; they accept a callbacks dictionary from the Controller, which links UI events to the appropriate business logic handlers.

## Data Persistence

* This system handles the saving and loading of application state using the Python `pickle` library.
* Each Course object, along with its enrolled students, is serialized into a binary `.pkl` file within a dedicated `course_data` directory.
* Data is automatically loaded into memory upon initialization and safely saved to disk during the shutdown sequence.

## Installation & Usage

1. Ensure you have Python installed on your system.
2. Clone or download this repository.
3. Run the application by executing the main script directly.

    ```bash
    python main.py
    ```
