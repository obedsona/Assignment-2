"""
#Name:Obed Sona
Date: 3/12/2025
Gradebook analyzer

"""

import csv
import statistics

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = "A"
        elif score >= 80:
            grades[name] = "B"
        elif score >= 70:
            grades[name] = "C"
        elif score >= 60:
            grades[name] = "D"
        else:
            grades[name] = "F"
    return grades

def grade_distribution(grades_dict):
    dist = {"A":0, "B":0, "C":0, "D":0, "F":0}
    for g in grades_dict.values():
        dist[g] += 1
    return dist

def pass_fail(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed

def print_results(marks_dict, grades_dict):
    print("\nName\tMarks\tGrade")
    print("-"*30)
    for name in marks_dict:
        print(f"{name}\t{marks_dict[name]}\t{grades_dict[name]}")

def load_csv(filename):
    marks = {}
    with open(filename, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) == 2:
                name, score = row
                marks[name] = int(score)
    return marks

def main():
    print("Welcome to GradeBook Analyzer!")
    while True:
        print("\nMenu:")
        print("1. Manual Entry")
        print("2. Load from CSV")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            marks = {}
            n = int(input("Enter number of students: "))
            for _ in range(n):
                name = input("Enter student name: ")
                score = int(input("Enter marks: "))
                marks[name] = score

        elif choice == "2":
            filename = input("Enter CSV filename: ")
            marks = load_csv(filename)

        elif choice == "3":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        # Analysis
        print("\n--- Analysis Summary ---")
        print("Average:", calculate_average(marks))
        print("Median:", calculate_median(marks))
        print("Highest:", find_max_score(marks))
        print("Lowest:", find_min_score(marks))

        grades = assign_grades(marks)
        dist = grade_distribution(grades)
        print("\nGrade Distribution:", dist)

        passed, failed = pass_fail(marks)
        print("\nPassed Students:", passed)
        print("Failed Students:", failed)

        print_results(marks, grades)

        # Bonus: Export to CSV
        export = input("\nDo you want to export results to CSV? (y/n): ")
        if export.lower() == "y":
            with open("final_results.csv", "w", newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["Name", "Marks", "Grade"])
                for name in marks:
                    writer.writerow([name, marks[name], grades[name]])
            print("Results exported to final_results.csv")

if __name__ == "__main__":
    main()
