# Student Result Management System

## Author Information

- Name: Dauda Sodiq Tolani  
- Matric No: 24/13889  
- Department: Computer Science  
- Course: SEN 201  

---

 Project Description

The Student Result Management System is a simple Python-based application designed to help in the calculation of student results.  

The system allows the user to:

- Enter a student's name  
- Enter scores for three subjects  
- Automatically calculate the total score  
- Automatically calculate the average score  
- Display the final result  

This project was developed as part of the SEN 201 course to demonstrate the full Software Development Life Cycle (SDLC).

---

 Software Development Life Cycle (SDLC)

 1. Planning Phase

The problem identified is that manual calculation of student results is slow and prone to human error.  

The objective of this project is to design and implement a simple system that can automatically calculate the total and average scores of a student.

---

 2. Requirement Analysis Phase

 Functional Requirements:
- The system shall accept the student name.
- The system shall accept three subject scores.
- The system shall calculate the total score.
- The system shall calculate the average score.
- The system shall display the student result.

 Non-Functional Requirements:
- The system should be easy to use.
- The system should run on any computer with Python installed.
- The system should give fast and accurate results.

---

 3. System Design Phase

 Inputs:
- student_name  
- score1  
- score2  
- score3  

 Processing:
- total = score1 + score2 + score3  
- average = total / 3  

 Outputs:
- Student name  
- Total score  
- Average score  

 Algorithm:

1. Start  
2. Input student_name  
3. Input score1, score2, score3  
4. Calculate total  
5. Calculate average  
6. Display student name, total, and average  
7. End  

---

 4. Implementation Phase

The system was implemented using the Python programming language.

 File Name:
student_result_management_system.py

 Variables Used:
- student_name  Adebayo
- score1  60,
- score2  70
- score3  80
- total  
- average  

These variable names match exactly with the names used in the system design phase.

---

 5. Testing Phase

The system was tested using different inputs to ensure that it works correctly.

 Example Test Case:

| Input                      | Expected Output           |
|---------------------------|--------------------------|
| Name: Adebayo             | Displays Adebayo         |
| Scores: 60, 70, 80        | Total = 210, Avg = 70    |

The system produced correct total and average values for all test cases.

---

 6. Deployment Phase

The project was deployed by uploading the source code to a GitHub repository so that it can be accessed and reviewed online.

---

 7. Maintenance Phase

Future improvements may include:

- Adding grade calculation (A, B, C, D, F)  
- Saving results to a file or database  
- Supporting multiple student records  

---

 How to Run the Program

1. Make sure Python is installed on your computer.  
2. Download or clone this repository.  
3. Open a terminal or command prompt in the project folder.  
4. Run the program using:

```bash
python student_result_management_system.py
