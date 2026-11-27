
TITLE = "Disneyland Review Analyser"

MAIN_MENU_OPTIONS = {
    "A": "View Data",
    "B": "Visualize Data",
    "C": "Export Data",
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

FILE_TYPES = {
    "A": "Export to .TXT file",
    "B": "Export to .CSV file",
    "C": "Export to .JSON file",
}

# TITLE OF THE APPLICATION
# -------------------------


def show_title():
    dashes = len(TITLE) * "-"
    print(dashes)
    print(TITLE)
    print(dashes)
    print()


# DISPLAY MENU OPTIONS ON SCREEN
# --------------------------------
def display_menu(options):
    for key, value in options.items():
        print(f"    [{key}] {value.replace("_", " ")}")

    # Selecting the option from the menu.
    print("\nEnter Choice: ", end="")
    choice = input().strip().upper()
    return choice


# USER INPUT AND CALL DISPLAY MENU FUNCTION
# -----------------------------------------
def display_menu_on_selection(menu):
    print("Please enter the letter which corresponds with your desired choice:")
    # Display main menu and return the selected menu choice.
    return display_menu(menu)


# VALIDATING USER INPUT
# ---------------------
def user_selection(menu):
    while True:
        # Display the sub-menu and return the user's choice.
        choice = display_menu_on_selection(menu)

        # Validation the input choice
        if choice not in menu:
            display_invalid_choice()
            continue
        else:
            confirm_choice(choice, menu)
            break
    return choice


# DISPLAY UNIQUE PARKS
# ----------------------
def unique_parks(reviews):
    parks = []
    # parks = list(set(reviews[-1]))
    for review in reviews:
        parks.append(review[-1])

    # Create list of unique parks
    unique_park_options = list(set(parks))

    # Assigning character for the park and converting the list to dictionary
    char_num = ord('A')  # Starting character A (ASCII character value)
    for park in unique_park_options:
        PARKS_OPTIONS[chr(char_num)] = park
        char_num += 1
    return PARKS_OPTIONS


# INPUT VALIDATIONS AND OUTPUT MESSAGE
# -------------------------------------
def confirm_choice(choice, menu_options):
    # Confirm a valid menu selection using the assigned wording.
    print(
        f"You have chosen option {choice} - {menu_options[choice].replace("_", " ")}.\n")


def display_invalid_choice():
    # Inform the user that their menu choice was not valid.
    print("Invalid menu choice!. Please try again.\n")


# USER INPUT FOR THE LOCATION
# ----------------------------
def location_input(reviews):
    print("Please type the location you would like to review: ")

    while True:
        location = input("Location: ").lower()
        for review in reviews:
            if review[-2].lower() == location:
                return location
        print("Please enter correct location!, try again.\n")


# USER INPUT FOR THE YEAR
# ------------------------
def year(reviews):
    print("Please type the year: ")

    while True:
        # collecting input for the year
        year_of_review = input("Year: ").strip()
        for review in reviews:
            if year_of_review in review[-3].split("-")[0]:  #
                return year_of_review
        print("Please enter year correctly!, try again.\n")
