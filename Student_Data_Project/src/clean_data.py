import pandas as pd

# MODULE 2 : DATA INSPECTION

def inspect_data(df):

    print("\nMODULE 2 : DATA INSPECTION")

    print("\nMissing Values")
    print(df.isnull().sum())

    print("\nDuplicate Records")
    print(df.duplicated().sum())

    print("\nDescriptive Statistics")
    print(df.describe())

    print("\nMemory Usage")
    print(df.memory_usage(deep=True))

    print("\nDataset Information")
    df.info()

    return df

# MODULE 3 : DATA CLEANING

def clean_data(df, output_folder):

    print("\nMODULE 3 : DATA CLEANING")

    # original number of records(no of rows)
    original_count = len(df)

    # remove extra space
    df.columns = df.columns.str.strip()

    # remove fully empty rows
    df = df.dropna(how="all")
    print("Remaining Rows :", len(df))

    # current size
    before = len(df)

    # remove duplicates
    df = df.drop_duplicates()

    # printing number of duplicates
    print("Duplicates Removed :", before - len(df))

    # converting marks to numerics
    df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

    # looping in numeric columns
    for col in ["StudyHours", "Attendance", "Marks"]:

        # check if columns exist
        if col in df.columns:

            numeric = pd.to_numeric(df[col], errors="coerce")

            mean_value = numeric.mean()

            missing = numeric.isnull().sum()

            if missing > 0:

                # fill missing values
                df[col] = numeric.fillna(round(mean_value, 1))

                print(
                    "Filled",
                    missing,
                    "missing value(s) in",
                    col,
                    "with",
                    round(mean_value, 1)
                )

    if "Name" in df.columns:

        # fill missing students name
        df["Name"] = df["Name"].fillna("Unknown")

    # convert numeric to column
    for col in ["StudyHours", "Attendance"]:

        df[col] = pd.to_numeric(df[col], errors="coerce")

    # remove remaining missing values
    df = df.dropna(subset=[
        "StudyHours",
        "Attendance",
        "Marks"
    ])

    before = len(df)
    # keep attendance b/w 0 to 100
    df = df[
        (df["Attendance"] >= 0) &
        (df["Attendance"] <= 100)
    ]

    # print removed attendance
    print("Invalid Attendance Removed :", before - len(df))

    before = len(df)
    # keep only validate hours b/w 0 to 24
    df = df[
        (df["StudyHours"] >= 0) &
        (df["StudyHours"] <= 24)
    ]

    # removed attendance
    print("Invalid StudyHours Removed :", before - len(df))

    before = len(df)
    # keep only validate marks
    df = df[
        (df["Marks"] >= 0) &
        (df["Marks"] <= 100)
    ]

    # removed marks
    print("Invalid Marks Removed :", before - len(df))

    # reset index
    df = df.reset_index(drop=True)
    # print Cleaning Summary
    print("\nCleaning Summary")
    print(original_count, "→", len(df), "records retained.")

    cleaned_path = f"{output_folder}/cleaned_data.csv"

    # Save cleaned data
    df.to_csv(cleaned_path, index=False)

    print("\nCleaned data saved to :", cleaned_path)

    return df