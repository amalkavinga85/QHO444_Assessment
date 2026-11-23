import csv

file = "disneyland_reviews.csv"  # set variable for the file path
def read_csv_rows(filepath=file):  # Read data from cvs and adding to a list

    reviews = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader) #skip header row
        for row in reader:
            reviews.append(row)
    return header, reviews


# OW COUNT OF THE DATA
#----------------------
def display_load_complete(row_count):
    print("The dataset has finished loading.")
    print(f"There are {row_count} rows in the dataset.\n")