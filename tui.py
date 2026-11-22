import process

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
BRANCHES_OPTIONS = {}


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


#DISPLAY UNIQUE BRANCHES
#-----------------------
def unique_branches(reviews):
    branches = []
    for review in reviews:
        branch = review[-1]
        # Populate unique branches
        if branch not in branches:
            branches.append(branch)


    #Assigning character for the branch and converting the list to dictionary
    char_num = ord('A') #Starting character A (ASCII character value)
    for n in branches:
        BRANCHES_OPTIONS[chr(char_num)] = n
        char_num += 1
    return BRANCHES_OPTIONS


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

def year(reviews):
    print("Please type the year: ")

    while True:
        year_of_review = input("Year: ").strip()
        for review in reviews:
            if year_of_review in review[-3].split("-")[0]:
                return year_of_review
        print("Please enter year correctly!, try again.\n")


#CLASS FOR THE REPORTS
#---------------------
class Reports:
    def __init__(self, year, branch, location):
        self.year = year
        self.branch = branch
        self.location = location
        self.header, self.reviews = process.read_csv_rows()

    #See all the reviews for a specific park.
    def reviews_by_branch(self):
        for review in self.reviews:
            branch = review[-1]

            #Only print reviews for the specific branch.
            if branch == self.branch:
                print(review)

    #See number of reviews for a specific branch and location.
    def number_of_reviews_by_branch_location(self):
        No_of_reviews = 0
        for review in self.reviews:
            branch = review[-1]
            location = review[-2].lower()

            #Only print reviews when both location and branch match.
            if branch == self.branch and location == self.location:
                No_of_reviews += 1

        print(f"Branch: {self.branch.replace("_", " ")}\nNumber of Reviews: {No_of_reviews} Reviews\n")

    ##See number of reviews for a specific park and year.
    def reviews_by_branch_year(self):
        sum_rating = 0
        number_of_ratings = 0
        for review in self.reviews:
            branch = review[-1]
            year_of_review = review[-3].split("-")[0]
            ratings = int(review[1])

            #Only print reviews when both year and branch match
            if branch == self.branch and year_of_review == self.year:
                 sum_rating += ratings
                 number_of_ratings += 1
        average_rating = sum_rating / number_of_ratings
        print(f"Branch: {self.branch.replace("_", " ")}\nAverage Rating: {average_rating:.2f} Ratings\n")



