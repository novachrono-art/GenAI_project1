import pandas as pd

# MODULE 4 : DATA TRANSFORMATION

# Assign Grade
def assign_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "F"
        
# Assign Pass/Fail
def assign_result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"

# Calculate Performance Score
def compute_performance_score(row):
    marks = row["Marks"] * 0.5
    attendance = row["Attendance"] * 0.3
    study = row["StudyHours"] / 10 * 100
    if study > 100:
        study = 100

    study = study * 0.2
    return round(marks + attendance + study, 2)

# Transform Data
def transform_data(df):
    print("\nMODULE 4 : DATA TRANSFORMATION")
    df["Grade"] = df["Marks"].apply(assign_grade)
    df["Result"] = df["Marks"].apply(assign_result)
    df["Performance Score"] = df.apply(compute_performance_score, axis=1)
    print(df[[
        "Name",
        "Marks",
        "Attendance",
        "StudyHours",
        "Grade",
        "Result",
        "Performance Score"
    ]].head())
    return df

# MODULE 5 : DATA FILTERING
def filter_data(df, folder):
    print("\nMODULE 5 : DATA FILTERING")
    # Top Students
    toppers = df[df["Grade"] == "A"]
    toppers = toppers.sort_values("Performance Score", ascending=False)
    toppers.to_csv(folder + "/toppers.csv", index=False)
    # Failed Students
    failed = df[df["Result"] == "Fail"]
    failed.to_csv(folder + "/failed_students.csv", index=False)
    # Low Attendance
    low_attendance = df[df["Attendance"] < 75]
    low_attendance.to_csv(folder + "/low_attendance.csv", index=False)
    # StudyHours > 8
    high_study = df[df["StudyHours"] > 8]
    high_study.to_csv(folder + "/high_study_hours.csv", index=False)
    print("Top Students :", len(toppers))
    print("Failed Students :", len(failed))
    print("Low Attendance :", len(low_attendance))
    print("StudyHours > 8 :", len(high_study))
    return toppers, failed, low_attendance, high_study

# MODULE 6 : DATA ANALYSIS

def analyze_data(df):

    print("\nMODULE 6 : DATA ANALYSIS")

    total = len(df)
    passed = len(df[df["Result"] == "Pass"])
    failed = len(df[df["Result"] == "Fail"])
    print("Average Marks :", df["Marks"].mean())
    print("Highest Marks :", df["Marks"].max())
    print("Lowest Marks :", df["Marks"].min())
    print("Average Attendance :", df["Attendance"].mean())
    print("Average StudyHours :", df["StudyHours"].mean())
    print("Pass Percentage :", passed / total * 100)
    print("Fail Percentage :", failed / total * 100)
    print("\nGrade Count")
    print(df["Grade"].value_counts().sort_index())
    analysis_results = {
        "total": total,
        "passed": passed,
        "failed": failed,
        "max_marks": df["Marks"].max(),
        "min_marks": df["Marks"].min(),
        "avg_marks": round(df["Marks"].mean(), 2),
        "avg_attendance": round(df["Attendance"].mean(), 2),
        "grade_dist": df["Grade"].value_counts().sort_index(),
    }
    return analysis_results

# MODULE 7 : SORTING
def sort_data(df, folder):
    print("\nMODULE 7 : SORTING")

    sorted_marks = df[["Name", "Marks"]].sort_values("Marks", ascending=False)
    print("\nSorted by Marks")
    print(sorted_marks)

    sorted_attendance = df[["Name", "Attendance"]].sort_values("Attendance", ascending=False)
    print("\nSorted by Attendance")
    print(sorted_attendance)

    sorted_study = df[["Name", "StudyHours"]].sort_values("StudyHours", ascending=False)
    print("\nSorted by StudyHours")
    print(sorted_study)

    # Save sorted results
    sorted_marks.to_csv(folder + "/sorted_by_marks.csv", index=False)
    sorted_attendance.to_csv(folder + "/sorted_by_attendance.csv", index=False)
    sorted_study.to_csv(folder + "/sorted_by_studyhours.csv", index=False)

    print("\nSorted data saved to :", folder)

    return sorted_marks, sorted_attendance, sorted_study

# MODULE 8 : GROUPING
def group_data(df, folder):
    print("\nMODULE 8 : GROUPING")

    avg_marks_by_grade = df.groupby("Grade")["Marks"].mean()
    print("\nAverage Marks by Grade")
    print(avg_marks_by_grade)

    count_by_grade = df.groupby("Grade")["Name"].count()
    print("\nStudents in Each Grade")
    print(count_by_grade)

    avg_attendance_by_grade = df.groupby("Grade")["Attendance"].mean()
    print("\nAverage Attendance by Grade")
    print(avg_attendance_by_grade)

    # combine into one summary table and save
    grouped_df = pd.DataFrame({
        "Average Marks": avg_marks_by_grade,
        "Student Count": count_by_grade,
        "Average Attendance": avg_attendance_by_grade
    }).reset_index()

    grouped_path = folder + "/grouped_by_grade.csv"
    grouped_df.to_csv(grouped_path, index=False)

    print("\nGrouped data saved to :", grouped_path)

    return grouped_df

# MODULE : TOP PERFORMERS

def get_top_performers(df, folder, n=10):

    print(f"\nTOP {n} STUDENTS BY PERFORMANCE SCORE")

    top_performers = df.sort_values(
        "Performance Score", ascending=False
    ).head(n)

    print(top_performers[[
        "Name",
        "Marks",
        "Attendance",
        "StudyHours",
        "Performance Score"
    ]])

    path = f"{folder}/top_{n}_performers.csv"
    top_performers.to_csv(path, index=False)

    print("\nTop performers saved to :", path)

    return top_performers

# MODULE 9 : STATISTICAL ANALYSIS
def statistical_analysis(df, folder):
    print("\nMODULE 9 : STATISTICAL ANALYSIS")
    cols = [
        "StudyHours",
        "Attendance",
        "Marks"
    ]
    print("\nMean")
    print(df[cols].mean())
    print("\nMedian")
    print(df[cols].median())
    print("\nMode")
    print(df[cols].mode().iloc[0])
    print("\nStandard Deviation")
    print(df[cols].std())
    print("\nVariance")
    print(df[cols].var())
    print("\nCorrelation Matrix")
    print(df[cols].corr())

    # build a summary table of the stats
    stats_df = pd.DataFrame({
        "Mean": df[cols].mean(),
        "Median": df[cols].median(),
        "Mode": df[cols].mode().iloc[0],
        "Std Dev": df[cols].std(),
        "Variance": df[cols].var()
    })
    stats_df.index.name = "Column"
    stats_df = stats_df.reset_index()

    stats_path = folder + "/statistical_summary.csv"
    stats_df.to_csv(stats_path, index=False)

    corr_path = folder + "/correlation_matrix.csv"
    df[cols].corr().to_csv(corr_path)

    print("\nStatistical summary saved to :", stats_path)
    print("Correlation matrix saved to :", corr_path)

    return stats_df