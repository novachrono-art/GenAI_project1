import os
from load_data import load_data
from clean_data import inspect_data, clean_data
from transform import transform_data
from analyze import (
    filter_data,
    analyze_data,
    sort_data,
    group_data,
    statistical_analysis,
    get_top_performers
)
from report import generate_report, export_summary, export_report_excel
from visualize import generate_visualizations


output_folder = "C:\\sers\\tilak\\Downloads\\Student_Data_Project\\Student_Data_Project\\output"

#1 make sure the output folder exists before anything tries to save into it
os.makedirs(output_folder, exist_ok=True)

df = None
analysis_results = None

while True:
    print("\n STUDENT DATA ANALYSIS SYSTEM ")
    print("1. Load Data")
    print("2. Inspect Data")
    print("3. Clean Data")
    print("4. Transform Data")
    print("5. Filter Data")
    print("6. Analyze Data")
    print("7. Sort Data")
    print("8. Group Data")
    print("9. Statistical Analysis")
    print("10. Generate Report")
    print("11. Export Summary")
    print("12. Generate Visualizations")
    print("13. Export Report to Excel")
    print("14. Show Top 10 Performers")
    print("15. Run Complete Project")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        # Bonus: allow the user to load any CSV file dynamically
        custom_path = input(
            "Enter path to CSV file (press Enter to use the default dataset): "
        ).strip()

        if custom_path:
            df = load_data(custom_path)
        else:
            df = load_data()

    elif choice == "2":
        if df is None:
            print("Please load the dataset first.")
        else:
            inspect_data(df)

    elif choice == "3":
        if df is None:
            print("Please load the dataset first.")
        else:
            df = clean_data(df, output_folder)

    elif choice == "4":
        if df is None:
            print("Please clean the dataset first.")
        else:
            df = transform_data(df)

    elif choice == "5":
        if df is None:
            print("Please transform the dataset first.")
        else:
            filter_data(df, output_folder)

    elif choice == "6":
        if df is None:
            print("Please transform the dataset first.")
        else:
            analysis_results = analyze_data(df)

    elif choice == "7":
        if df is None:
            print("Please transform the dataset first.")
        else:
            sort_data(df, output_folder)

    elif choice == "8":
        if df is None:
            print("Please transform the dataset first.")
        else:
            group_data(df, output_folder)

    elif choice == "9":
        if df is None:
            print("Please transform the dataset first.")
        else:
            statistical_analysis(df, output_folder)

    elif choice == "10":
        if analysis_results is None:
            print("Please run Data Analysis first.")
        else:
            generate_report(df, analysis_results, output_folder)

    elif choice == "11":
        export_summary(output_folder)

    elif choice == "12":
        if df is None:
            print("Please transform the dataset first.")
        else:
            generate_visualizations(df, output_folder)

    elif choice == "13":
        if analysis_results is None:
            print("Please run Data Analysis first.")
        else:
            export_report_excel(df, analysis_results, output_folder)

    elif choice == "14":
        if df is None:
            print("Please transform the dataset first.")
        else:
            get_top_performers(df, output_folder, n=10)

    elif choice == "15":
        print("\nRunning Complete Project...\n")

        df = load_data()
        inspect_data(df)
        df = clean_data(df, output_folder)
        df = transform_data(df)
        filter_data(df, output_folder)
        analysis_results = analyze_data(df)
        sort_data(df, output_folder)
        group_data(df, output_folder)
        statistical_analysis(df, output_folder)
        get_top_performers(df, output_folder, n=10)
        generate_report(df, analysis_results, output_folder)
        export_report_excel(df, analysis_results, output_folder)
        generate_visualizations(df, output_folder)
        export_summary(output_folder)

        print("\nProject Completed Successfully!")

    elif choice == "0":
        print("Thank You!")
        break

    else:
        print("Invalid choice. Please try again.")