# Name: ____________________
# Roll Number: ____________________
# Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): ")) for j in range(4))
    students.append((roll, name, marks))

# Nested tuple: (roll_no, name, (m1, m2, m3, m4))
students = tuple(students)

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

print("\n========== STUDENT REPORT ==========")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage, total, letter))
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll:<10} {name:<18} Total: {total:6.1f}  Percentage: {percentage:6.2f}%  Grade: {letter}")

if results:
    topper = max(results, key=lambda x: x[1])
    lowest = min(results, key=lambda x: x[1])
    print("\nClass topper:", topper[0], "-", f"{topper[1]:.2f}%")
    print("Lowest scorer:", lowest[0], "-", f"{lowest[1]:.2f}%")
    print("\nSubject-wise averages:")
    for i, total in enumerate(subject_totals, 1):
        print(f"Subject {i}: {total / n:.2f}")
    print("Students passing all subjects:", passed_all)

    ranked = tuple((name, percentage) for name, percentage, _, _ in
                   sorted(results, key=lambda x: x[1], reverse=True))
    print("\nRanked tuple (name, percentage):")
    print(ranked)
