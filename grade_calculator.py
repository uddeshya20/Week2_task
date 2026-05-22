"""
Title: Student Grade Calculator
Author: Python Beginner Student
Course: Week 2 Task
Description: A Python CLI application that prompts for a student's name and marks,
             validates the input using a loop, calculates the final grade using
             conditional statements, and outputs an encouraging message.
"""

def determine_grade_and_message(marks):
    """
    Business Logic function that evaluates marks and maps them to structural 
    academic grades and custom encouraging feedback.
    """
    # Technical Requirement: Use if-elif-else statements for grading logic
    # Technical Requirement: Add encouraging messages for each grade
    if marks >= 90:
        grade = "A"
        message = "Phenomenal work! You are mastering this material! 🌟"
    elif marks >= 80:
        grade = "B"
        message = "Very Good! Keep it up! 👍"
    elif marks >= 70:
        grade = "C"
        message = "Good effort! With a bit more practice, you'll soar! 📈"
    elif marks >= 60:
        grade = "D"
        message = "Passed! Let's review the weak spots to improve next time. 📚"
    else:
        grade = "F"
        message = "Don't lose heart! Mistakes are just proof that you are trying. 💪"
        
    return grade, message


def get_valid_marks():
    """
    Handles input collection and enforces standard constraint boundaries.
    """
    # Technical Requirement: Use while loop to handle invalid inputs
    while True:
        try:
            raw_input = input("Enter marks (0-100): ").strip()
            marks = float(raw_input)
            
            # Technical Requirement: Add input validation (marks 0-100 only)
            if 0 <= marks <= 100:
                return marks
            else:
                print("❌ Invalid Range! Marks must be strictly between 0 and 100. Try again.\n")
                
        except ValueError:
            print("❌ Invalid Type! Please enter a valid numerical number (e.g., 85 or 92.5).\n")


def main():
    print("=========================================")
    print("      STUDENT GRADE CALCULATOR ENGINE    ")
    print("=========================================\n")
    
    student_name = input("Enter student name: ").strip()
    if not student_name:
        student_name = "Anonymous Student"
        
    # Capture verified marks using our validation loop
    validated_marks = get_valid_marks()
    
    # Process grading parameters via a dedicated helper function
    grade, feedback = determine_grade_and_message(validated_marks)
    
    # Display results matching the course sample output structure
    print("\n📊 RESULT FOR PROGRESS REPORT:")
    print("-----------------------------------------")
    print(f"Student Name: {student_name}")
    print(f"Marks:        {validated_marks:g}/100")
    print(f"Grade:        {grade}")
    print(f"Message:      {feedback}")
    print("-----------------------------------------")


if __name__ == "__main__":
    main()