# Name: ____________________
# Roll Number: ____________________
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student_{i:02d}" for i in range(1, 21)],
    "Math": [85, 72, 91, 66, 78, 88, 59, 95, 81, 74, 69, 90, 83, 77, 62, 86, 93, 71, 80, 68],
    "Physics": [80, 75, 89, 70, 74, 92, 65, 88, 79, 72, 68, 94, 85, 76, 60, 82, 90, 73, 84, 67],
    "Chemistry": [78, 69, 94, 64, 82, 85, 61, 91, 76, 70, 72, 88, 80, 74, 66, 89, 95, 68, 79, 71],
    "English": [90, 82, 87, 75, 80, 91, 70, 93, 85, 78, 73, 89, 86, 81, 69, 88, 92, 76, 84, 72],
    "Computer": [95, 88, 96, 72, 85, 94, 68, 98, 90, 80, 75, 97, 91, 83, 70, 92, 99, 79, 87, 74]
}

df = pd.DataFrame(data)
subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def assign_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)

print("Student performance data:")
print(df.to_string(index=False))
print("\nSubject averages:")
print(df[subjects].mean())

# Chart 1: Bar chart of average marks by subject.
averages = df[subjects].mean()
plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages, label="Average marks")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
for bar, value in zip(bars, averages):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{value:.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# Chart 2: Grade distribution pie chart.
grade_counts = df["Grade"].value_counts().sort_index()
plt.figure(figsize=(7, 7))
explode = [0.1 if value == grade_counts.max() else 0 for value in grade_counts]
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        startangle=90, explode=explode)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# Chart 3: Histogram of overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved charts:")
print("1. subject_average_bar.png")
print("2. grade_distribution_pie.png")
print("3. percentage_histogram.png")
