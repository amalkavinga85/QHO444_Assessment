import csv
import json
import tui
import visual


# Read data from cvs and adding to a list
def read_csv_rows(filepath="disneyland_reviews.csv"):

    reviews = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)  # skip header row
        for row in reader:
            reviews.append(row)
    return header, reviews


# OW COUNT OF THE DATA
# ----------------------
def display_load_complete(row_count):
    print("The dataset has finished loading.")
    print(f"There are {row_count} rows in the dataset.\n")


# LISTING REVIEWS BY PARK AND CALCULATE AVERAGE PER LOCATION
# -----------------------------------------------------------
def reviews_location_park(reviews):
    unique_park_selections = tui.PARKS_OPTIONS.values()  # List of unique parks

    for park in unique_park_selections:  # Going through each park
        # -------------------#
        average_by_park = {}  # to hold the dicts for location, averages by park
        # -------------------#

        reviews_by_park = visual.reviews_for_specific_park(
            park, reviews)  # Filtering out reviews by the park
        locations = []  # List of unique locations
        for review in reviews_by_park:
            locations.append(review[-2])

        # creating list of unique locations to use in the loop
        unique_locations = list(set(locations))

        # ------------------#
        all_locations = []  # To hold the dict pairs of location, average
        # ------------------#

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
            location_dict = {"location": location,
                             "average": round(average, 2)}
            # Creating a list to collect all location, average per parks
            all_locations.append(location_dict)

        # Adding all the averages per location to the related park
        average_by_park[park] = all_locations

        for key, value in average_by_park.items():  # Create a table with the data
            print(
                # Header
                f"|{"-" * 48}|\n| {key}{" " * (35 - len(key))}|  Average  |\n|{"-" * 48}|")
            for x in value:
                location = x['location']
                average = x['average']
                print(
                    f"| {location}{"-" * (35 - len(location))}|{"-" * (9 - len(str(average)))} {average} |")
            print(f"|{"-" * 48}|\n")


# CLASS FOR THE REPORTS
# ----------------------
class Reports:
    def __init__(self, year, park, location):
        self.year = year
        self.park = park
        self.location = location
        self.header, self.reviews = read_csv_rows()

    def reviews_by_park(self):  # See all the reviews for a specific park.
        header = self.header
        print(header)  # Header row

        for review in self.reviews:
            park = review[-1]
            if park == self.park:  # Only print reviews for the specific park.
                print(review)

    # See number of reviews for a specific park and location.
    def number_of_reviews_by_park_location(self):
        No_of_reviews = 0
        for review in self.reviews:
            park = review[-1]
            location = review[-2].lower()

            # Only print reviews when both location and park match.
            if park == self.park and location == self.location:
                No_of_reviews += 1

        print(
            f"park: {self.park.replace("_", " ")}\nNumber of Reviews: {No_of_reviews} Reviews\n")

    # See number of reviews for a specific park and year.
    def reviews_by_park_year(self):
        sum_rating = 0
        number_of_ratings = 0
        for review in self.reviews:
            park = review[-1]
            year_of_review = review[-3].split("-")[0]
            ratings = int(review[1])

            # Only print reviews when both year and park match
            if park == self.park and year_of_review == self.year:
                sum_rating += ratings
                number_of_ratings += 1
        average_rating = sum_rating / number_of_ratings
        print(
            f"park: {self.park.replace("_", " ")}\nAverage Rating: {average_rating:.2f} Ratings\n")


# GENERATE SUMMARY TO WRITE ON THE FILE
# --------------------------------------
class Summary:
    def __init__(self):
        self.header, self.reviews = read_csv_rows()

    def data_process(self):
        parks = tui.unique_parks(self.reviews)
        parks = parks.values()

        parks_summary = {}

        for park in parks:
            data = {}  # collecting data to write the file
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
            data['Number of Reviews'] = number_of_reviews
            data['Number of Positive Reviews'] = positive_reviews
            data['Total Ratings'] = total_rating
            data['Average Rating'] = round(total_rating / number_of_reviews, 2)
            data['Number of Countries'] = len(set(countries))

            parks_summary[park] = data

        return parks_summary


# EXPORT TO FILE BASED ON USER SELECTED FILE EXTENSION
# ----------------------------------------------------
class ExportFiles:
    def __init__(self, data):
        self.data = data

    def to_txt(self):  # Create text file
        with open("parks.txt", "w", encoding="utf-8") as f:
            for park, stats in self.data.items():
                f.write(f"{park}\n")
                for key, value in stats.items():
                    f.write(f"  {key}: {value}\n")
                f.write("\n")

    def to_csv(self):  # Create CSV file
        field_names = set()  # Unique field names in inner dictionary
        for stats in self.data.values():
            field_names.update(stats.keys())

        all_fields = list(field_names)  # Converting set to a list
        # Inserting "Park" field name at the beginning of the field names.
        all_fields.insert(0, "Park")

        with open("parks.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=all_fields)
            writer.writeheader()

            # Manually assigned field names to use in csv header
            num_reviews = "Number of Reviews"
            num_pos_reviews = "Number of Positive Reviews"
            tot_rating = "Total Ratings"
            avg_rating = "Average Rating"
            num_countries = "Number of Countries"

            for park, stats in self.data.items():
                writer.writerow({
                    "Park": park,
                    num_reviews: stats[num_reviews],
                    num_pos_reviews: stats[num_pos_reviews],
                    tot_rating: stats[tot_rating],
                    avg_rating: stats[avg_rating],
                    num_countries: stats[num_countries],
                })

    def to_json(self):  # Create JSON file
        with open("Summary.json", "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=4)
