# 🎓 Student Performance Data Handling and Analysis System

A complete data handling system built with **Pandas** covering all 11 modules.

## 📁 Folder Structure

```text
Student_Data_Project/
├── data/
│   └── student_dataset_v2.csv      ← Raw dataset
├── output/
│   ├── cleaned_data.csv
│   ├── toppers.csv
│   ├── failed_students.csv
│   ├── low_attendance.csv
│   ├── high_study_hours.csv
│   ├── report.csv
│   └── performance_dashboard.png   ← (if matplotlib installed)
├── src/
│   ├── load_data.py                ← Module 1
│   ├── clean_data.py               ← Modules 2 & 3
│   ├── transform.py                ← Module 4 (wrapper)
│   ├── analyze.py                  ← Modules 4–9
│   └── report.py                   ← Modules 10 & 11
├── main.py                         ← Entry point
└── README.md
```

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas matplotlib openpyxl

# Run full pipeline
python main.py

# Run with interactive menu (Bonus)
python main.py --menu
```

## Requirements

- Python 3.10 or above
- Pandas
- Matplotlib (Optional)
- OpenPyXL (Optional)

## ✨ Features

- Load student dataset from CSV
- Inspect dataset
- Clean missing and duplicate data
- Transform marks into grades and results
- Calculate performance score
- Filter students based on different criteria
- Perform statistical analysis
- Generate reports
- Export CSV and Excel files
- Interactive menu
- Performance dashboard using Matplotlibpy

## 📦 Modules Covered

| Module | Description |
| -------- | ------------- |
| 1 | Data Loading |
| 2 | Data Inspection |
| 3 | Data Cleaning |
| 4 | Data Transformation (Grade, Result and Performance Score) |
| 5 | Data Filtering (toppers, failed, low attendance, high study hours) |
| 6 | Data Analysis (averages, percentages, distribution) |
| 7 | Sorting |
| 8 | Grouping with groupby() |
| 9 | Statistical Analysis (mean, median, mode, std, variance, correlation) |
| 10 | Report Generation |
| 11 | Export Data |

## ⭐ Bonus Tasks Completed

- ✅ Visualizations using Matplotlib (4-panel dashboard)
- ✅ Interactive menu-driven application (`--menu` flag)
- ✅ Top 10 students by Performance Score
- ✅ Export reports to CSV and Excel formats

## 📊 Grade Scale

| Marks | Grade | Result |
| ------ | ------- | -------- |
| 90–100 | A | Pass |
| 75–89 | B | Pass |
| 60–74 | C | Pass |
| 40–59 | D | Pass |
| 0–39 | F | Fail |

## 🧮 Performance Score Formula

```text
Performance Score =
(Marks × 0.5)
+ (Attendance% × 0.3)
+ (min(StudyHours / 10 × 100, 100) × 0.2)
```
