import pandas as pd

# MODULE 10 : REPORT GENERATION

def build_report_df(analysis_results):

    # builds the report rows shared by both the CSV and Excel exports
    total = analysis_results["total"]
    passed = analysis_results["passed"]
    failed = analysis_results["failed"]

    grade_dist = analysis_results["grade_dist"]
    #  report rows
    report_rows = [
        {"Metric": "Total Students",
         "Value": total},

        {"Metric": "Passed Students",
         "Value": passed},

        {"Metric": "Failed Students",
         "Value": failed},

        {"Metric": "Pass Percentage (%)",
         "Value": round(passed / total * 100, 2)},

        {"Metric": "Fail Percentage (%)",
         "Value": round(failed / total * 100, 2)},

        {"Metric": "Highest Marks",
         "Value": analysis_results["max_marks"]},

        {"Metric": "Lowest Marks",
         "Value": analysis_results["min_marks"]},

        {"Metric": "Average Marks",
         "Value": analysis_results["avg_marks"]},

        {"Metric": "Average Attendance",
         "Value": analysis_results["avg_attendance"]}
    ]

    #  grade-wise 
    for grade, count in grade_dist.items():
        report_rows.append({
            "Metric": "Grade " + grade + " Count",
            "Value": count
        })

    return pd.DataFrame(report_rows)


def generate_report(df, analysis_results, output_folder):

    #final summary report.
    print("\nMODULE 10 : REPORT GENERATION")

    report_df = build_report_df(analysis_results)

    # Save report 
    report_path = f"{output_folder}/report.csv"
    report_df.to_csv(report_path, index=False)

    print("\nFinal Report")
    print(report_df)
    print("\nReport Saved To")
    print(report_path)

    return report_df

# MODULE 12B : EXCEL EXPORT

def export_report_excel(df, analysis_results, output_folder):

    print("\nMODULE : EXCEL EXPORT")

    report_df = build_report_df(analysis_results)

    grade_dist_df = analysis_results["grade_dist"].reset_index()
    grade_dist_df.columns = ["Grade", "Count"]

    excel_path = f"{output_folder}/report.xlsx"

    try:
        with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
            report_df.to_excel(writer, sheet_name="Summary Report", index=False)
            grade_dist_df.to_excel(writer, sheet_name="Grade Distribution", index=False)
            df.to_excel(writer, sheet_name="Full Data", index=False)

        print("Excel report saved to :", excel_path)

    except ImportError:
        print("openpyxl is required for Excel export. Install it with : pip install openpyxl")
        return None

    return excel_path

# MODULE 11 : EXPORT SUMMARY

def export_summary(output_folder):
    # Print a summary of all exported files.
    print("\nMODULE 11 : EXPORT SUMMARY")

    expected_files = [
        "cleaned_data.csv",
        "toppers.csv",
        "failed_students.csv",
        "low_attendance.csv",
        "high_study_hours.csv",
        "sorted_by_marks.csv",
        "sorted_by_attendance.csv",
        "sorted_by_studyhours.csv",
        "grouped_by_grade.csv",
        "statistical_summary.csv",
        "correlation_matrix.csv",
        "top_10_performers.csv",
        "report.csv"

    ]

    print("\nOutput Folder")
    print(output_folder)
    for file in expected_files:
        path = f"{output_folder}/{file}"
        try:
            file_df = pd.read_csv(path)
            print(file, "-", file_df.shape[0], "rows x", file_df.shape[1], "columns")
        except (FileNotFoundError, pd.errors.EmptyDataError):
            print(file, "- NOT FOUND")

    # Excel report and image visualizations are checked separately
    # since they are not plain CSV files
    import os

    extra_files = [
        "report.xlsx",
        "grade_distribution.png",
        "marks_distribution.png",
        "studyhours_vs_marks.png",
        "attendance_vs_marks.png",
        "pass_fail_pie.png"
    ]

    for file in extra_files:
        path = f"{output_folder}/{file}"
        if os.path.exists(path):
            print(file, "- Found")
        else:
            print(file, "- NOT FOUND")