import csv
import tui
import visual

def read_csv_rows(filepath="disneyland_reviews.csv"):  # Read data from cvs and adding to a list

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


# CLASS FOR THE REPORTS
#----------------------
class Reports:
    def __init__(self, year, park, location):
        self.year = year
        self.park = park
        self.location = location
        self.header, self.reviews = read_csv_rows()

    def reviews_by_park(self):  # See all the reviews for a specific park.
        for review in self.reviews:
            park = review[-1]
            if park == self.park: # Only print reviews for the specific park.
                print(review)

    def number_of_reviews_by_park_location(self):  # See number of reviews for a specific park and location.
        No_of_reviews = 0
        for review in self.reviews:
            park = review[-1]
            location = review[-2].lower()

            if park == self.park and location == self.location: # Only print reviews when both location and park match.
                No_of_reviews += 1

        print(f"park: {self.park.replace("_", " ")}\nNumber of Reviews: {No_of_reviews} Reviews\n")


    def reviews_by_park_year(self):  # See number of reviews for a specific park and year.
        sum_rating = 0
        number_of_ratings = 0
        for review in self.reviews:
            park = review[-1]
            year_of_review = review[-3].split("-")[0]
            ratings = int(review[1])

            if park == self.park and year_of_review == self.year:  # Only print reviews when both year and park match
                 sum_rating += ratings
                 number_of_ratings += 1
        average_rating = sum_rating / number_of_ratings
        print(f"park: {self.park.replace("_", " ")}\nAverage Rating: {average_rating:.2f} Ratings\n")


# LISTING REVIEWS BY PARK AND CALCULATE AVERAGE PER LOCATION
#-----------------------------------------------------------
def reviews_location_park(reviews):
    unique_park_selections = tui.PARKS_OPTIONS.values()  # List of unique parks

    for park in unique_park_selections:  # Going through each park
        # -------------------#
        average_by_park = {} # to hold the dicts for location, averages by park
        # -------------------#

        reviews_by_park = visual.reviews_for_specific_park(park, reviews)  # Filtering out reviews by the park
        locations = [] # List of unique locations
        for review in reviews_by_park:
            locations.append(review[-2])

        unique_locations = list(set(locations)) # creating list of unique locations to use in the loop

        #------------------#
        all_locations = [] # To hold the dict pairs of location, average
        #------------------#

        for location in unique_locations:  # Iterate through each location
            # Variables for the calculation
            total_reviews = 0
            number_of_reviews = 0

            # Iterating through each review and totaling reviews to calculate average per location
            for review in reviews_by_park:
                if location == review[-2]:
                    total_reviews += int(review[1])
                    number_of_reviews += 1

            average = total_reviews / number_of_reviews

            # Creating dict for each location and average
            location_dict = {"location" : location, "average" : round(average, 2)}
            all_locations.append(location_dict)  #Creating a list to collect all location, average per parks

        average_by_park[park] = all_locations  # Adding all the averages per location to the related park

        for key, value in average_by_park.items():  # Create a table with the data
            print(
            f"|{"-" * 48}|\n| {key}{" " * (35 - len(key))}|  Average  |\n|{"-" * 48}|")
            for x in value:
                location = x['location']
                average = x['average']
                print(f"| {location}{"-" * (35 - len(location))}|{"-" * (9 - len(str(average)))} {average} |")
            print(f"|{"-" * 48}|\n")


# GENERATE SUMMARY TO WRITE ON THE FILE
#--------------------------------------


#number of reviews for each park
#number of positive reviews
#average review score
#number of countries reviewed each park

class Summary:
    def __init__(self, file_extension):
        self.header, self.reviews = read_csv_rows()
        self.file_extension = file_extension

    def data_process(self):
        parks = tui.unique_parks(self.reviews)
        parks = parks.values()

        parks_summary = {}
        summary = {} # collecting data to write the file
        for park in parks:

            number_of_reviews = 0  # Number of reviews per park
            positive_reviews = 0  # Rating is >= 3
            countries = []  # Countries per park
            total_rating = 0  # Total rating per park

            for review in self.reviews:
                if review[-1] == park:
                    number_of_reviews += 1
                    countries.append(review[-2])
                    total_rating += int(review[1])

                    if int(review[1]) >= 3:  # Positive reviews
                        positive_reviews += 1

            # Appending data to "data" dictionary
            summary['Number of Reviews'] = number_of_reviews
            summary['Number of Positive Reviews'] = positive_reviews
            summary['Total Ratings'] = total_rating
            summary['Average Rating'] = round(total_rating / number_of_reviews,2)
            summary['Number of Countries'] = len(set(countries))

            parks_summary[park] = summary
        print(parks_summary)
        parks_summary = {}

        # return summary


# EXPORT TO FILE BASED ON USER SELECTED FILE EXTENSION
# ----------------------------------------------------
class ExportFiles:
    def __init__(self, filetype, data):
        self.filetype = filetype
        self.data = data

    def to_file(self):
        pass
