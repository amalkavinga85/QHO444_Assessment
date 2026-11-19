import csv

#set variable for the file path
file = "disneyland_reviews.csv"

#Read data from cvs and adding to a list
def read_csv_rows(filepath=file):

    reviews = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader) #skip header row
        for row in reader:
            reviews.append(row)
            reviews.append(row)
    return header, reviews


#ROW COUNT OF THE DATA
#----------------------
def display_load_complete(row_count):
    print("The dataset has finished loading.")
    print(f"There are {row_count} rows in the dataset.\n")