  # non-interactive backend, safe for scripts without a display
import matplotlib.pyplot as plt

# MODULE 12 : DATA VISUALIZATION

def generate_visualizations(df, output_folder):

    print("\nMODULE 12 : DATA VISUALIZATION")

    saved_files = []

    # 1. Grade Distribution - Bar Chart
    plt.figure(figsize=(8, 5))
    grade_counts = df["Grade"].value_counts().sort_index()
    plt.bar(grade_counts.index, grade_counts.values, color="steelblue")
    plt.title("Grade Distribution")
    plt.xlabel("Grade")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    grade_path = f"{output_folder}/grade_distribution.png"
    plt.savefig(grade_path)
    plt.show()
    print("Saved :", grade_path)
    saved_files.append(grade_path)

    # 2. Marks Distribution - Histogram
    plt.figure(figsize=(8, 5))
    plt.hist(df["Marks"], bins=10, color="darkorange", edgecolor="black")
    plt.title("Marks Distribution")
    plt.xlabel("Marks")
    plt.ylabel("Frequency")
    plt.tight_layout()
    marks_path = f"{output_folder}/marks_distribution.png"
    plt.savefig(marks_path)
    plt.show()
    print("Saved :", marks_path)
    saved_files.append(marks_path)

    # 3. StudyHours vs Marks - Scatter Plot
    plt.figure(figsize=(8, 5))
    plt.scatter(df["StudyHours"], df["Marks"], alpha=0.6, color="seagreen")
    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    plt.tight_layout()
    scatter_path = f"{output_folder}/studyhours_vs_marks.png"
    plt.savefig(scatter_path)
    plt.show()
    print("Saved :", scatter_path)
    saved_files.append(scatter_path)

    # 4. Attendance vs Marks - Scatter Plot
    plt.figure(figsize=(8, 5))
    plt.scatter(df["Attendance"], df["Marks"], alpha=0.6, color="purple")
    plt.title("Attendance vs Marks")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Marks")
    plt.tight_layout()
    att_path = f"{output_folder}/attendance_vs_marks.png"
    plt.savefig(att_path)
    plt.show()
    print("Saved :", att_path)
    saved_files.append(att_path)

    # 5. Pass vs Fail - Pie Chart
    plt.figure(figsize=(6, 6))
    result_counts = df["Result"].value_counts()
    plt.pie(
        result_counts.values,
        labels=result_counts.index,
        autopct="%1.1f%%",
        colors=["mediumseagreen", "indianred"]
    )
    plt.title("Pass vs Fail")
    plt.tight_layout()
    pie_path = f"{output_folder}/pass_fail_pie.png"
    plt.savefig(pie_path)
    plt.show()
    print("Saved :", pie_path)
    saved_files.append(pie_path)

    print("\nAll visualizations saved to :", output_folder)

    return saved_files