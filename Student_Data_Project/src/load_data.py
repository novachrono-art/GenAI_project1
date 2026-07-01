import pandas as pd

# MODULE 1 : DATA LOADING

filepath = r"C:\Users\tilak\Downloads\Student_Data_Project\Student_Data_Project\data\student_dataset_v2.csv"

def load_data(filepath=filepath):
    print("\nMODULE 1 : DATA LOADING")

    df = pd.read_csv(filepath)

    print("\nFile Loaded Successfully")
    print(filepath)

    print("\nFirst 5 Records")
    print(df.head())

    print("\nLast 5 Records")
    print(df.tail())

    print("\nNumber of Rows :", df.shape[0])
    print("Number of Columns :", df.shape[1])

    print("\nColumn Names")
    print(list(df.columns))

    print("\nData Types")
    print(df.dtypes)

    return df