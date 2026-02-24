# 23. Create a nested dictionary to represent student records. 
students = {
    "student1": {
        "name": "Alice",
        "age": 20,
        "grades": {
            "math": 85,
            "science": 90
        }
    },
    "student2": {
        "name": "Bob",
        "age": 22,
        "grades": {
            "math": 78,
            "science": 88
        }
    }
}
# Example usage
def print_student_records(students):
    for student_id, student_info in students.items():
        print(f"ID: {student_id}")
        print(f"Name: {student_info['name']}")
        print(f"age: {student_info['age']}")
        print("Grades:")
        for subject, grade in student_info['grades'].items():
            print(f"{subject}:{grade}")
print_student_records(students)
