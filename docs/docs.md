
# COMP218: Introduction to Computer Programming with Python - Technical Documentation & User guide

**Presented by:** _Sebastian Leon_

**Student-ID:** _3768749_

**Time spent:** _approx 31 hours._

## 1. Interpretation

### Project Overview

The project requires the creation of a management system focused on students, courses, and assessments.

## Data Requirements

### For Students

The system should capture and store:

* **Student name**
* **Student ID**
* **Name of tutor assigned**
* **List of assessment records:** This list will include the assessment ID, weight of the assessment, and mark. The list will be captured once the student is added to a course.

### For Courses

The system should capture and store:

* **Course number**
* **Course name**
* **Revision number**
* **List of students**
* **Professor**
* **List of assessment items with schedule:** This list should include the assessment ID, assessment name, and weight. The weight should add 100%.

---

## System Functionalities

The system should offer the following functionalities:

* **Add a new course** and its corresponding assessments.
* **Store the information** of courses added.
* **Show all courses** at the start of the system.
* **Select a specific course** and add students to it.
* **View the list of students** in a course.
* **Input assessment results** for students by course.
* **Calculate final grades** for students by course.
* **Permanent storage** of data added to the system.
* **Shut down button** to exit the system.

## 2. Analysis

From the description of requirements, we know that there are several actions a user can perform throughout our software. Because adding all functionalities in a single window would have a negative impact on the user experience, it is necessary to design software that uses multiple windows. This allows the user to find each section easily, interact in a friendly manner, and validate the result of operations instantly.

Defining a conceptual architecture is not optional. Although the program is not overly complex, abstracting components will make it easier to debug, test, and develop, avoiding pitfalls and ensuring each part can be easily maintained. After reviewing several architectures suitable for integrating UI, functionality, and data persistence, a hybrid implementation of MVC will be used.

This architecture separates the program into three well-defined layers or components. As requested in the requirements, our data layer consists of classes that abstract and model courses and students. This layer must offer data persistence by using the `pickle` module. Regarding the UI, the MVC pattern defines it as a set of views. While usually implemented using OOP, in this case, I will define each view as a function to reduce development time. The general processing of user interactions, the flow of views, and validation logic are handled by a controller, which in this case will be a set of functions.

**Considerations:**

* To leave the data logic exclusively encapsulated within the model classes, I will use methods and class methods to retrieve and save instances.
* It is necessary to define a mechanism to link students to courses. Because there are no requirements or constraints on how students are enrolled in a course, I will define a list of `Student` instances within each course. However, a better approach would consider the use of an enrollment class that serves as a link between unique students and unique courses.
* It is necessary to define a routing or redirect system to ensure buttons on the interface take users to the correct screens.

The process to create this project will have the following stages:

1. User flow definition.
2. Views definition.
3. Architecture selection.
4. Architecture explanation.
5. Program development.

### 3. Architecture

#### 3.1 User Flow Definition

First, let's define the actions that the problem requires the user to perform:

1. **Requirement A** indicates that the user must be able to add new courses while validating the assessment schedule.
2. **Requirement D** indicates that the user must be able to press a button that allows the visualization of the list of courses.
3. **Requirement E** suggests that the user can select a course from the list to visualize details.
4. **Requirements F and G** indicate that the user must be able to visualize a list of students enrolled in a selected course and also have the option to add more students to said course.
5. **Requirements H and I** indicate that the user must be able to select a student from the student list on the selected course to update and visualize the final grade. _(NOTE: The final grade will be considered the current grade because there are no conditions set for the finalization of a course)._

The following is a list of user flows that include basic validations mentioned in the project requirements. Additionally, we consider the fact that any action involving instantiating objects will result in the invocation of methods on the model to save a `.pkl` file.

We meet items 1 and 2 on the list above by setting the entry point of navigation on the UI as a home screen. Consequently, the home screen will include options to visualize the list of courses or add a new course using a form. The general user flow for adding a new course is shown in the figure below:

<div align="center">
  <img src="./assets/user_flow_add_course.png" height="600px" alt="User Flow Diagram - Add Course">
</div>

To meet requirements 3, 4, and 5, we allow the user to select a course from the list to display details and enable the addition or visualization of enrolled students. The following is the user flow to visualize and/or enroll students in the course:

<div align="center">
  <img src="./assets/user_flow_add_student.png" height="600px" alt="User Flow Diagram - Add Student">
</div>

Finally, we meet requirement 5 by adding options to update marks for a selected student as follows:

<div align="center">
  <img src="./assets/user_flow_update_mark.png" height="600px" alt="User Flow Diagram - Update Mark">
</div>

In summary, our UI will iterate over the following views:

* **Home:** Contains a button for viewing the list of courses and a button for creating a new course.
* **Create Course Form:** A form that allows the user to create a new course. Specific fields will be defined once the model has been fixed.
* **List of Courses:** Displays a list of courses and allows the user to select a course to visualize details.
* **Course Details:** Displays all information about a course and includes buttons to visualize the list of enrolled students.
* **List of Students:** Displays a list of enrolled students and allows the addition of new students. It allows the user to select a specific student to visualize details and update marks.
* **Student Details:** Displays all information about a student, including the current grade and list of assessments. Allows the selection of an assessment to update its mark.
* **Assessment Mark Update:** Allows the update of a specific mark.

#### 3.2 Hybrid MVC Architecture

During the analysis of this project, I realized that having a formal structure to organize the components would be beneficial. It allows us to focus on specific functionalities without creating highly coupled code that is difficult to read and modify. Taking into consideration that we will use classes to model the real-world entities of our problem, I considered using an OOP approach to define other components as well. However, this was discarded due to time restrictions, and a hybrid alternative approach will be implemented. This hybrid approach defines the controller and the views following a procedural approach, essentially defining a set of functions and using functions as first-class members to handle redirections, user actions, and data extraction as callbacks.

The MVC architecture pattern divides the program into 3 layers: Model, View, and Controller. The layers can be edited independently because they have a particular role in the application. However, the independence between layers does not imply disconnection; at some point, integration between layers is vital because they need to communicate to perform their tasks, as illustrated later in this document.

The Controller component will serve as the main orchestrator and is responsible for general navigation, model interaction, validation, and initialization of the program. To implement navigation between windows, a controller will return the call of a view, sending multiple controller functions as parameters. These functions handle the response to specific events on that view, such as redirections or capturing information provided by the user.

The Views are simply a collection of functions where each one defines the set of widgets that make up a single window. Each window will receive the root element of the application (the root window in `tkinter`) to avoid defining the interface as a global variable. As mentioned above, each view can receive functions to be executed as a response to events.

The Model will be based primarily on the requirements defined in the project description.

##### 3.2.1 Model

The following UML class diagram illustrates how the model is defined. Objects of type `Course` instantiate objects of the class `Student` to specify the enrolled students.

<div align="center">
  <img src="./assets/UML_classes.png" height="500px" alt="UML Class Diagram">
</div>

**1. Class: Student**
This class represents an individual student enrolled in a course.

**Attributes (Data):**

* **`_name`**: The student's full name.
* **`_tutor_name`**: The name of the tutor assigned to the student.
* **`_student_id`**: A unique ID number automatically assigned using a class-level counter (`_id_counter`).
* **`_start_date`**: The timestamp of when the student object was created (enrollment date).
* **`_assessment_records`**: A list of tuples storing the student's grades. Each tuple contains `(assessment_id, weight, mark)`.

**Methods (Actions):**

* **`__init__`**: The constructor that initializes the student with a name and tutor, generating a unique ID and timestamp.
* **`final_grade` (Property)**: A calculated property that loops through `_assessment_records` to compute the student's total weighted grade.
* **`update_assessment_score`**: A specific method to find an assessment by its ID and update the `mark` (score) for that student.
* **Getters/Setters**: Public properties (like `@property def name`) that allow safe access to the protected variables.
* **Class Methods**: `set_counter` restores the value of the counter used to set the attribute `_student_id` after the program loads previous courses.

**2. Class: Course**
This class acts as a container for students and defines the rules (assessments) for the course.

**Attributes (Data):**

* **`_course_number`**: The code identifying the course (e.g., "COMP101").
* **`title`**: The human-readable name of the course.
* **`professor_name`**: The name of the instructor.
* **`_rev_number`**: A revision number to track updates to the course version.
* **`_assessment_schedule`**: A "master list" of assessments that applies to all students, stored as tuples of `(id, name, weight)`.
* **`_list_of_students`**: A list containing all the `Student` objects enrolled in this course.

**Methods (Actions):**

* **`add_student`**: A factory method that creates a new `Student` object, initializes their gradebook with 0s based on the course's assessment schedule, and adds them to the list.
* **`save_to_file`**: Serializes (converts to binary) the entire Course object (including all its students) and saves it to a `.pkl` file using the `pickle` library.
* **Class Method**: `load_from_file` is a static utility that reads a binary `.pkl` file and reconstructs the Course object and its data.

##### 3.2.2 Controllers, Views, and Models

**Types of Controllers:**

The architecture will separate the application logic into two distinct categories of controllers to maintain a clean structure.

1. **Navigation Controllers**
    These functions are responsible for the flow of the application. They act as orchestrators that prepare the user interface. Their primary duties include:
    * **Initializing Views:** They call specific view functions to render screens (e.g., `show_home`, `show_add_course_form`).
    * **Injecting Dependencies:** They create the `callbacks` dictionary that links user actions (like "Back" or "Submit") to specific logic handlers.
    * **Routing:** They decide which screen appears next based on the application state.

2. **Validation (Data) Controllers**
    These functions handle the business logic and data integrity. They are triggered by the user's actions via callbacks. Their primary duties include:
    * **Input Validation:** They check that user input is correct (e.g., ensuring a student name is not empty or a grade is between 0 and 100).
    * **Model Interaction:** They communicate with the Data Models (`Course`, `Student`) to create objects or update records.
    * **Error Handling:** They invoke warning dialogs if data is invalid, preventing bad data from entering the system.

The interaction mechanism between controllers, views, and models can be easily understood by reviewing the following sequence diagram.

<div align="center">
  <img src="./assets/invocation_diagram.png" height="750px" alt="Invocation Sequence Diagram">
</div>

The diagram illustrates how the application moves data and logic between different layers without them becoming permanently tied together. The Callback serves as the "backbone" or connector in this process.

1. **The Preparation (Defining the Path):** The Navigation Controller first decides what logic should happen next. It packages these instructions into a dictionary called `callbacks`. For example, it defines that "Submit" should trigger the validation logic.
2. **The Handoff (Passing Control):** The Navigation Controller passes this `callbacks` package to the GUI View. The View does not know what the instructions do; it simply receives them and attaches them to the specific buttons (like the "Submit" button).
3. **The Trigger (Connecting Layers):** When the User interacts with the interface (e.g., clicks a button), the View activates the specific callback it was holding. This action bridges the gap between the visual layer (View) and the logic layer (Validation Controller).
4. **The Transition (Moving Forward):** Once the callback is executed, the Validation Controller takes over. It processes the data and, upon success, calls the next Navigation Controller. This completes the cycle and allows the application to transition smoothly to the next screen.

In summary, the View relies on the Callback to know _what_ to do, while the Controller provides the _how_. This separation ensures that the visual interface remains independent of the business logic.

Now that the general overview of the technical implementation of the layers has been defined, we can define the main sequence diagrams to explain how the requirements are satisfied.

**Sequence Diagrams:**

**Initialization Sequence:**
This diagram illustrates the startup process when the user launches the application. First, the `main.py` script calls the `run` function in the controller, which initializes the main window. The controller then enters a loop to scan the "course_data" folder, calling `Course.load_from_file` for each file found to reconstruct the course objects. Once all data is loaded into memory, the controller invokes `show_home_view`, which renders the main dashboard for the user.

<div align="center">
  <img src="./assets/sequence_diagram_initialization.png" height="400px" alt="Initialization Sequence Diagram">
</div>

**Add Course Sequence:**
This diagram depicts the flow when a user creates a new course. The process begins when the user clicks "Add New Course," prompting the view to execute the `add_course` callback. The controller responds by displaying the "Add Course" form. After the user fills in the details and clicks "Submit," the view triggers the submit callback, sending the input data to the `validate_and_create_course` function. This function creates a new `Course` object, saves it to a file, and finally instructs the view to display the updated list of courses.

<div align="center">
  <img src="./assets/sequence_diagram_add_course.png" height="500px" alt="Add Course Sequence Diagram">
</div>

**Add Student Sequence:**
This diagram shows how a student is enrolled in a specific course. It starts with the user clicking "Add Student," which triggers the controller to display the student entry form. When the user submits the student's name and tutor, the view passes this data to `validate_and_create_student`. The controller then calls the `add_student` method on the current course object, which instantiates a new `Student` and generates their assessment records. Finally, the system saves the updated course file and refreshes the student list view.

<div align="center">
  <img src="./assets/sequence_diagram_add_student.png" height="500px" alt="Add Student Sequence Diagram">
</div>

**Update Mark Sequence:**
This diagram outlines the process of grading a student's assessment. The user first selects a specific assessment row in the student detail view, which triggers the controller to show the "Update Mark" form. When the user inputs a new grade and submits it, the `validate_and_update_mark` function executes. This updates the specific assessment record in the student object's memory. The controller then refreshes the view to show the new grade and the recalculated weighted total.

<div align="center">
  <img src="./assets/sequence_diagram_update_mark.png" height="510px" alt="Update Mark Sequence Diagram">
</div>

The general architecture can be summarized by the following architecture call graph:

<div align="center">
  <img src="./assets/Architecture_call_diagram.png" height="900px" alt="Architecture Call Diagram">
</div>

### 4. Modules, Functions, and Files

**Application Documentation: Modules, Classes, and Functions**:

**1. Module: main.py**
**Purpose:** Serves as the entry point for the application. It bootstraps the system by calling the controller.

* **`main()`**: The primary execution function. It immediately delegates control to `controller.run()` to start the application logic.

**2. Module: models.py**
**Purpose:** Defines the data structures (`Course`, `Student`) and handles data persistence (saving/loading files).

**Class: Student**
Represents an individual student enrolled in a course.

* **`__init__(self, name, tutor_name)`**: Constructor. Initializes a new student with a name, tutor, unique ID, and timestamp.
* **`set_counter(cls, value)`**: Class method. Updates the static ID counter to ensure unique IDs after loading data from files.
* **`name` (Property)**: Getter/Setter for the student's name.
* **`student_id` (Property)**: Read-only getter for the unique student ID.
* **`start_date` (Property)**: Read-only getter for the enrollment timestamp.
* **`tutor_name` (Property)**: Getter/Setter for the tutor's name.
* **`assessment_records` (Property)**: Read-only getter for the list of grades.
* **`final_grade` (Property)**: Calculates the student's total grade based on weighted assessment scores.
* **`update_assessment_score(self, assessment_id, new_mark)`**: Updates the mark for a specific assessment identified by its ID.

**Class: Course**
Represents a Course containing students and assessment logic.

* **`__init__(self, course_number, title, professor_name)`**: Constructor. Creates a new course and initializes empty lists for students and assessments.
* **`course_name` (Property)**: Returns a formatted string combining the course number and revision (e.g., `COMP101_rev1`).
* **`course_number` (Property)**: Getter/Setter for the course code.
* **`date_initial_offering` (Property)**: Getter for the course creation date.
* **`rev_number` (Property)**: Getter/Setter for the revision number.
* **`assessment_schedule` (Property)**: Getter/Setter for the list of assessments defined for the course.
* **`list_of_students` (Property)**: Getter/Setter for the list of enrolled students.
* **`add_student(self, name, tutor_name)`**: Creates a new `Student` object, initializes their gradebook with 0s, and adds them to the course.
* **`save_to_file(self)`**: Serializes the course object using `pickle` and saves it to the `course_data` directory.
* **`load_from_file(cls, filepath)`**: Class method. Reads a binary pickle file and reconstructs the `Course` object.

**3. Module: views.py**
**Purpose:** Handles the Graphical User Interface (GUI). It contains functions to render specific screens using `tkinter`.

* **`clear_window(root)`**: Utility function. Destroys all widgets in the main window to prepare for drawing a new screen.
* **`show_home_view(root, callbacks)`**: Renders the main dashboard with "Add New Course" and "View Course List" buttons.
* **`show_add_course_view(root, callbacks)`**: Displays the form to create a new course. Includes logic to dynamically add/remove assessment rows.
* **`show_course_list_view(root, courses, callbacks)`**: Renders a table (Treeview) listing all available courses.
* **`show_course_info_view(root, course, callbacks)`**: Shows detailed metadata for a selected course, including its assessment schedule.
* **`show_student_list_view(root, course, callbacks)`**: Renders a table listing all students enrolled in the current course.
* **`show_student_detail_view(root, course, student, callbacks)`**: Displays a specific student's info and their grades. Allows selecting an assessment to update.
* **`show_update_mark_view(root, assessment, callbacks)`**: Renders a form to update the score for a specific assessment.
* **`show_add_student_form_view(root, callbacks)`**: Displays the form to register a new student (Name and Tutor).

**4. Module: controller.py**
**Purpose:** Orchestrates the application flow (Navigation) and handles business logic (Validation). It bridges the Model and View layers.

**Startup / Shutdown:**

* **`run()`**: Initializes the main Tkinter window, loads data, and sets up the menu.
* **`load_data()`**: Scans the `course_data` directory and loads all `.pkl` files into memory.
* **`shutdown()`**: Saves all current course data to disk and closes the application.

**Navigation Controllers:**

* **`show_home()`**: Prepares callbacks and invokes the Home View.
* **`show_add_course_form()`**: Prepares callbacks for submission/cancellation and invokes the Add Course View.
* **`show_course_list()`**: Checks if courses exist. If yes, invokes the Course List View; otherwise, prompts to create one.
* **`show_course_info()`**: Prepares callbacks and invokes the Course Detail View for the currently selected course.
* **`show_student_list()`**: Checks if students exist. If yes, invokes the Student List View; otherwise, prompts to add one.
* **`show_add_student_form()`**: Prepares callbacks and invokes the Add Student View.
* **`show_student_detail()`**: Prepares callbacks and invokes the Student Detail View for the currently selected student.

**Business Logic & Event Handlers:**

* **`validate_and_create_course(course_data, assessments_data)`**: Validates course inputs (unique IDs, 100% total weight). If valid, creates a `Course` object and saves it.
* **`vallidate_and_create_student(student_data)`**: Validates student inputs. If valid, calls `course.add_student()` and saves the file.
* **`validate_and_update_mark(data)`**: Validates that the mark is a number between 0-100. If valid, updates the student's record.
* **`handle_select_course(index)`**: Updates the `current_course` global variable based on the user's selection.
* **`handle_select_student(index)`**: Updates the `current_student` global variable based on the user's selection.
* **`handle_select_assessment(a_idx)`**: Prepares the data for the specific assessment selected and opens the Update Mark View.

## User Guide

In this section, you can find a brief user guide showing the different sections and functionalities of the system.

### 1. Initial Menu / Home

The first section that the user will see once they open the system will allow them to add a new course or view the course list.

![image](assets/1_home.png)

If the user clicks "View Course List" before any course has been created, they will see the next window:

![image](assets/2_view_course_before_courses_exist.png)

Users can select yes or no depending on their need.

### 2. Add New Course

Users can create a new course by selecting "Yes" in the section previously presented or they can click on add new course directly. This is the form they will need to complete:

![image](assets/3_create_new_course.png)

Course creation date will be stored by the system.

### 2.1 Add Assessments to a course

When creating the course, the user should add the assessments and their weight. Total weight should add to a 100%, otherwise the next window will propmt the user to make corrections:

![image](assets/4_assessment_weight.png)

Once the assessment weights and course id have been validated. The user will see a window verifying that the course was successfully added.

![image](assets/5_course_creation_success.png)

### 3. View Course List

Users will have the option to see course list after they have created a new course or directly from the initial menu.

![image](assets/6_view_course_list.png)

### 3.1 View Course Details

Once the user clicks on a course, they will see the course details: name, ID, revision, creation date, professor and assessments. From this view there's also a button available to view or add students to the course.

![image](assets/6_view_course_details.png)

### 4. Add students to a course

Once the user selects a course, they will have the option to see current students if any, if not they will see the next window:

![image](assets/7_add_student_window1.png)

If the user selects that they want to add a student, these are the details they need to include:

![image](assets/8_add_student_2.png)

### 5. View students in a course

Once students have been created, the user will see the list and will have the option to see details by student if they click on the student name.

![image](assets/9_student_list.png)

### 6. Add student marks

The user will have the option to add marks to a student created in a course. The system will show the final grade based on the current marks.

![image](assets/10_add_mark.png)

Once the mark has been added, the system will show the weighted grade:

![image](assets/11_student_grades.png)

### 7. Shut Down Button and Data Storage

Across the different views the user has a shut down button available to save the information entered and exit the system.

![image](assets/12_shut_down.png)
