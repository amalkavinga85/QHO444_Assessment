import process
import visual

TITLE= "Disneyland Review Analyser"

MAIN_MENU_OPTIONS = {
    "A": "View Data",
    "B": "Visualize Data",
    "X": "Exit",
}
SUB_MENU_OPTION_A = {
    "A": "View Reviews by Park",
    "B": "Number of Reviews by Park and Reviewer Location",
    "C": "Average Score per year by Park",
    "D": "Average Score per Park by Reviewer Location",
}
SUB_MENU_OPTION_B = {
    "A": "Most reviewed Parks",
    "B": "Park Ranking by Nationality",
    "C": "Most Popular Month by Park",
}
PARKS_OPTIONS = {}

MONTHS = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December",
}


#TITLE OF THE APPLICATION
#------------------------
def show_title():
    dashes = len(TITLE) * "-"
    print(dashes)
    print(TITLE)
    print(dashes)
    print()


#DISPLAY MENU OPTIONS ON SCREEN
#-------------------------------------------
def display_menu(options):
    for key, value in options.items():
        print(f"    [{key}] {value.replace("_", " ")}")

    #Selecting the option from the menu.
    print("\nEnter Choice: ", end="")
    choice = input().strip().upper()
    return choice


#USER INPUT AND CALL DISPLAY MENU FUNCTION
#-----------------------------------------
def display_menu_on_selection(menu):
    print("Please enter the letter which corresponds with your desired choice:")
    #Display main menu and return the selected menu choice.
    return display_menu(menu)


#VALIDATING USER INPUT
#---------------------
def user_selection(menu):
    while True:
        #Display the sub-menu and return the user's choice.
        choice = display_menu_on_selection(menu)

        # Validation the input choice
        if choice not in menu:
            display_invalid_choice()
            continue
        else:
            confirm_choice(choice, menu)
            break
    return choice


#DISPLAY UNIQUE PARKS
#-----------------------
def unique_parks(reviews):
    parks = []
    # parks = list(set(reviews[-1]))
    for review in reviews:
        parks.append(review[-1])

    #Create list of unique parks
    unique_parks = list(set(parks))

    #Assigning character for the park and converting the list to dictionary
    char_num = ord('A') #Starting character A (ASCII character value)
    for park in unique_parks:
        PARKS_OPTIONS[chr(char_num)] = park
        char_num += 1
    return PARKS_OPTIONS


##INPUT VALIDATIONS MESSAGE OUTPUT
#---------------------------------
def confirm_choice(choice, menu_options):
    #Confirm a valid menu selection using the assigned wording.
    print(f"You have chosen option {choice} - {menu_options[choice].replace("_", " ")}.\n")


def display_invalid_choice():
    #Inform the user that their menu choice was not valid.
    print("Invalid menu choice!. Please try again.\n")


##USER INPUT FOR THE LOCATION
#----------------------------
def location_input(reviews):
    print("Please type the location you would like to review: ")

    while True:
        location = input("Location: ").lower()
        for review in reviews:
            if review[-2].lower() == location:
                return location
        print("Please enter correct location!, try again.\n")


#Collecting user input for the year
def year(reviews):
    print("Please type the year: ")

    while True:
        year_of_review = input("Year: ").strip()
        for review in reviews:
            if year_of_review in review[-3].split("-")[0]:
                return year_of_review
        print("Please enter year correctly!, try again.\n")


def reviews_location_park(reviews):
    #List of unique parks
    unique_parks = PARKS_OPTIONS.values()

    #Going through each park
    for park in unique_parks:
        # -------------------
        average_by_park = {} # to hold the dicts for location, averages by park
        # -------------------

        #Filtering out reviews by the park
        reviews_by_park = visual.reviews_for_specific_park(park, reviews)

        #List of unique locations
        locations = []
        for review in reviews_by_park:
            locations.append(review[-2])

        #creating list of unique locations to use in the loop
        unique_locations = list(set(locations))

        #-----------------
        all_locations = [] # to hold the dict pairs of location, average
        #-----------------

        #Iterate through each location
        for location in unique_locations:

            # Variables for the calculation
            total_reviews = 0
            number_of_reviews = 0

            #Iterating through each review and totaling reviews to calculate average per location
            for review in reviews_by_park:
                if location == review[-2]:
                    total_reviews += int(review[1])
                    number_of_reviews += 1

            average = total_reviews / number_of_reviews

            #Creating dict for each location and average
            location_dict = {"location" : location, "average" : round(average, 2)}
            #Creating a list to collect all location, average per parks
            all_locations.append(location_dict)

        #Adding all the averages per location to the related park
        average_by_park[park] = all_locations

        for key, value in average_by_park.items():
            #Create a table with the data
            print(
            f"|{"-" * 48}|\n| {key}{" " * (35 - len(key))}|  Average  |\n|{"-" * 48}|")
            for x in value:
                location = x['location']
                average = x['average']
                print(f"| {location}{"-" * (35 - len(location))}|{" " * (10 - len(str(average)))}{average} |")
            print(f"|{"-" * 48}|\n")


#CLASS FOR THE REPORTS
#---------------------
class Reports:
    def __init__(self, year, park, location):
        self.year = year
        self.park = park
        self.location = location
        self.header, self.reviews = process.read_csv_rows()

    #See all the reviews for a specific park.
    def reviews_by_park(self):
        for review in self.reviews:
            park = review[-1]

            #Only print reviews for the specific park.
            if park == self.park:
                print(review)

    #See number of reviews for a specific park and location.
    def number_of_reviews_by_park_location(self):
        No_of_reviews = 0
        for review in self.reviews:
            park = review[-1]
            location = review[-2].lower()

            #Only print reviews when both location and park match.
            if park == self.park and location == self.location:
                No_of_reviews += 1

        print(f"park: {self.park.replace("_", " ")}\nNumber of Reviews: {No_of_reviews} Reviews\n")

    ##See number of reviews for a specific park and year.
    def reviews_by_park_year(self):
        sum_rating = 0
        number_of_ratings = 0
        for review in self.reviews:
            park = review[-1]
            year_of_review = review[-3].split("-")[0]
            ratings = int(review[1])

            #Only print reviews when both year and park match
            if park == self.park and year_of_review == self.year:
                 sum_rating += ratings
                 number_of_ratings += 1
        average_rating = sum_rating / number_of_ratings
        print(f"park: {self.park.replace("_", " ")}\nAverage Rating: {average_rating:.2f} Ratings\n")



