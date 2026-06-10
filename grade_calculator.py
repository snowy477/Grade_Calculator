name = "Tauzeeh Tanzeel"

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

def grade_comment(grade):
    if grade == "A":
        return "Excellent"
    elif grade == "B":
        return "Very Good"
    elif grade == "C":
        return "Good"
    elif grade == "D":
        return "Needs Improvement"
    else:
        return "Fail"

while True:
    try:
        num_students = int(input("Enter number of students: "))
        if num_students > 0:
            break
        else:
            print("Enter a positive number.")
    except ValueError:
        print("Invalid input.")

results = []

for i in range(num_students):
    print(f"\nStudent {i+1}")

    student_name = input("Enter student name: ")

    marks = []

    for j in range(1, 4):
        while True:
            try:
                mark = float(input(f"Enter marks for Subject {j}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input.")

    average = sum(marks) / 3
    grade = calculate_grade(average)
    comment = grade_comment(grade)

    results.append([student_name, marks, average, grade, comment])

print("\n" + "=" * 80)
print("STUDENT GRADE REPORT")
print("=" * 80)

print(f"{'Name':<15}{'Average':<12}{'Grade':<10}{'Comment'}")
print("-" * 80)

averages = []

for student in results:
    print(f"{student[0]:<15}{student[2]:<12.2f}{student[3]:<10}{student[4]}")
    averages.append(student[2])

class_average = sum(averages) / len(averages)
highest = max(averages)
lowest = min(averages)

print("\n" + "=" * 80)
print("CLASS STATISTICS")
print("=" * 80)

print(f"Class Average : {class_average:.2f}")
print(f"Highest Score : {highest:.2f}")
print(f"Lowest Score  : {lowest:.2f}")

while True:
    choice = input("\nDo you want to search a student? (yes/no): ").lower()

    if choice == "yes":
        search_name = input("Enter student name: ")

        found = False

        for student in results:
            if student[0].lower() == search_name.lower():
                print("\nStudent Found")
                print(f"Name    : {student[0]}")
                print(f"Average : {student[2]:.2f}")
                print(f"Grade   : {student[3]}")
                print(f"Comment : {student[4]}")
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "no":
        break

    else:
        print("Enter yes or no.")

file = open("student_results.txt", "w")

file.write("STUDENT GRADE REPORT\n")
file.write("=" * 50 + "\n")

for student in results:
    file.write(
        f"{student[0]} | Average: {student[2]:.2f} | Grade: {student[3]} | Comment: {student[4]}\n"
    )

file.write("\n")
file.write(f"Class Average: {class_average:.2f}\n")
file.write(f"Highest Score: {highest:.2f}\n")
file.write(f"Lowest Score: {lowest:.2f}\n")

file.close()

print("\nResults saved to student_results.txt")

while True:
    print("\nMENU")
    print("1. View Statistics")
    print("2. Exit")

    try:
        option = int(input("Enter choice: "))

        if option == 1:
            print(f"\nClass Average : {class_average:.2f}")
            print(f"Highest Score : {highest:.2f}")
            print(f"Lowest Score  : {lowest:.2f}")

        elif option == 2:
            print("Program Ended.")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Enter a valid number.")

