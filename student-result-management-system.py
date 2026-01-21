# Student Result Management System

print("STUDENT RESULT MANAGEMENT SYSTEM")

student_name = input("Enter student name: ")

score1 = float(input("Enter score for Subject 1: "))
score2 = float(input("Enter score for Subject 2: "))
score3 = float(input("Enter score for Subject 3: "))

total = score1 + score2 + score3
average = total / 3

print("\n--- Student Result ---")
print("Student Name:", student_name)
print("Total Score:", total)
print("Average Score:", average)
