"""
Project: Student Grade Tracker
Pre-Work Section C — Python Fundamentals
Estimated time: 45-60 minutes

Objective: Build a data processing script that reads student grades from
a CSV, calculates averages, assigns letter grades, and writes a summary report.

Your job: implement all the functions marked with # TODO.
Do NOT modify the function signatures or the main() function.
"""

import csv


# ============================================================
# FUNCTION 1: Load data from CSV
# ============================================================

def load_students(filepath: str) -> list[dict]:
    try:
        with open(filepath, newline="") as f:
            reader = csv.DictReader(f)
            return [row for row in reader]
    except FileNotFoundError:
        print(f"Error: file not found — {filepath}")
        return []


    # TODO: Open the file with open(), use csv.DictReader to read rows,
    #       return a list of dicts.
    #       Hint: use "with open(filepath) as f:" and a list comprehension
    #       or a for loop to collect rows.
    pass


# ============================================================
# FUNCTION 2: Calculate average, handling missing values
# ============================================================

def calculate_average(grades: list) -> float | None:
    valid = []
    for g in grades:
        try:
            valid.append(float(g))
        except (ValueError, TypeError):
            pass

    if not valid:
        return None

    return round(sum(valid) / len(valid), 1)

    # TODO: Convert each item to float using try/except.
    #       Skip items that raise ValueError or are empty strings.
    #       If the resulting list is empty, return None.
    #       Otherwise return round(sum / count, 1).
    pass


# ============================================================
# FUNCTION 3: Assign letter grade
# ============================================================

def get_letter_grade(average: float | None) -> str:
    if average is None:
        return "N/A"
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
    

    # TODO: Use if/elif/else to return the correct letter grade.
    pass


# ============================================================
# FUNCTION 4: Generate summary report
# ============================================================

def generate_report(students: list[dict]) -> dict:
    results = []
    for student in students:
        grades = [student["math"], student["science"], student["english"], student["history"]]
        avg = calculate_average(grades)
        letter = get_letter_grade(avg)
        results.append({
            "name": student["student_name"],
            "average": avg,
            "grade": letter
        })

    valid_averages = [r["average"] for r in results if r["average"] is not None]
    class_average = round(sum(valid_averages) / len(valid_averages), 1) if valid_averages else None

    distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for r in results:
        if r["grade"] != "N/A":
            distribution[r["grade"]] += 1

    return {
        "total_students": len(students),
        "class_average": class_average,
        "highest_average": max(valid_averages) if valid_averages else None,
        "lowest_average": min(valid_averages) if valid_averages else None,
        "grade_distribution": distribution,
        "students": results
    }

    # TODO: For each student:
    #   1. Extract grades (math, science, english, history values)
    #   2. Call calculate_average()
    #   3. Call get_letter_grade()
    #   4. Build the student summary dict
    # Then compute class-level stats from all the averages.
    pass


# ============================================================
# FUNCTION 5: Write report to a file
# ============================================================

def write_report(report: dict, filepath: str) -> None:
    with open(filepath, "w") as f:
        f.write("=" * 35 + "\n")
        f.write("     STUDENT GRADE REPORT\n")
        f.write("=" * 35 + "\n\n")

        f.write(f"Total students:   {report['total_students']}\n")
        f.write(f"Class average:    {report['class_average']}\n")
        f.write(f"Highest average:  {report['highest_average']}\n")
        f.write(f"Lowest average:   {report['lowest_average']}\n")

        f.write("\nGrade Distribution:\n")
        for grade, count in sorted(report["grade_distribution"].items()):
            f.write(f"  {grade}: {count}\n")

        f.write("\nIndividual Results:\n")
        f.write("-" * 35 + "\n")
        for s in report["students"]:
            avg = f"{s['average']:.1f}" if s["average"] is not None else "N/A"
            f.write(f"  {s['name']:<20} Avg: {avg:<6} Grade: {s['grade']}\n")

        f.write("=" * 35 + "\n")

    # TODO: Open the file in write mode ("w").
    #       Write each section with f-strings.
    #       Use f.write() or print(..., file=f).
    pass


# ============================================================
# MAIN — do not modify
# ============================================================

def main():
    print("Loading student data...")
    students = load_students("data/students.csv")
    print(f"Loaded {len(students)} students.")

    print("Generating report...")
    report = generate_report(students)

    print("\n--- Summary ---")
    print(f"Total students:   {report['total_students']}")
    print(f"Class average:    {report['class_average']}")
    print(f"Highest average:  {report['highest_average']}")
    print(f"Lowest average:   {report['lowest_average']}")

    print("\nGrade Distribution:")
    for grade, count in sorted(report["grade_distribution"].items()):
        print(f"  {grade}: {count}")

    print("\nTop 5 students:")
    sorted_students = sorted(
        [s for s in report["students"] if s["average"] is not None],
        key=lambda s: s["average"],
        reverse=True
    )
    for s in sorted_students[:5]:
        print(f"  {s['name']:<20} {s['average']:.1f}  ({s['grade']})")

    write_report(report, "grade_report.txt")
    print("\nReport written to grade_report.txt")


if __name__ == "__main__":
    main()
