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


##INPUT VALIDATIONS MESSAGE OUTPUT
#---------------------------------
def confirm_choice(choice, menu_options):
    #Confirm a valid menu selection using the assigned wording.
    print(f"You have chosen option {choice} - {menu_options[choice].replace("_", " ")}.\n")

def display_invalid_choice():
    #Inform the user that their menu choice was not valid.
    print("Invalid menu choice!. Please try again.\n")


#ASKING USER TO ENTER PARK NAME
#------------------------------
def selected_park():
    pass



class Reports:
    def __init__(self, year, branch, location):
        self.year = year
        self.branch = branch
        self.location = location
        self.header, self.reviews = process.read_csv_rows()

    def reviews_by_park(self):
        for review in self.reviews:
            if review[-1] == self.location:
                print(review)



