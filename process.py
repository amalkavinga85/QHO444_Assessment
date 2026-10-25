import csv

#set variable for the file path
file_location = "disneyland_reviews.csv"

#Read data from cvs and adding to a list
def read_csv_rows(filepath=file_location):

    data = []
    with open(filepath, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader) #skip header row
        for row in reader:
            data.append(row)
    return data

