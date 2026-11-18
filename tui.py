TITLE= "Disneyland Review Analyser"

MAIN_MENU_OPTIONS = {
    "A": "View Data",
    "B": "Visualize Data",
    "X": "Exit",
}

SUB_MENU_DATA_OPTIONS = {
    "A": "View Reviews by Park",
    "B": "Number of Reviews by Park and Reviewer Location",
    "C": "Average Score per year by Park",
    "D": "Average Score per Park by Reviewer Location",
}

VISUALIZE_OPTIONS = {
    "A": "Most reviewed Parks",
    "B": "Park Ranking by Nationality",
    "C": "Most Popular Month by Park",
}

def show_title():
    #Display the title of the application.
    dashes = len(TITLE) * "-"
    print(dashes)
    print(TITLE)
    print(dashes)
    print()

def display_load_complete(row_count):
    print("The dataset has finished loading.")
    print(f"There are {row_count} rows in the dataset.\n")


#Code block for display meny items according to the choice.
def display_menu(options):
    for key, value in options.items():
        print(f"    [{key}] {value}")

    #Selecting the option from the menu.
    print("\nEnter Choice: ", end="")
    choice = input().strip().upper()
    return choice

########################### MENUS ###########################################################
# #In this block of code, displaying the menu based on user input, and return selected choice

#Function for display main menu.
def display_main_menu():
    print("Please enter the letter which corresponds with your desired choice:")
    #Display main menu and return the selected menu choice.
    return display_menu(MAIN_MENU_OPTIONS)

#Display sub menu options.
def display_sub_menu():
    print("Please enter one of the following options:")
    # Display main menu and return the selected menu choice.
    return display_menu(SUB_MENU_DATA_OPTIONS)

#Display visualize options menu .
def display_visualize_menu():
    print("Please enter one of the following options:")
    # Display main menu and return the selected menu choice.
    return display_menu(VISUALIZE_OPTIONS)


########################### MAIN MENU SELECTION ################################################
#Main menu selection "A" - view data
def option_view_data():
    while True:
        #Display the View Data sub-menu and receive the user's choice.
        choice = display_sub_menu()
        # Validation the input choice
        if choice not in SUB_MENU_DATA_OPTIONS:
            display_invalid_choice()
            continue
        else:
            confirm_choice(choice, SUB_MENU_DATA_OPTIONS)
            break

#Main menu selection "B" - visualize data
def option_visualize_data():
    while True:
        #Display the Visualize Data sub-menu and receive the user's choice.
        choice = display_visualize_menu()
        # Validation the input choice
        if choice not in VISUALIZE_OPTIONS:
            display_invalid_choice()
            continue
        else:
            confirm_choice(choice, VISUALIZE_OPTIONS)
            break

########################### VALIDATIONS ######################################################
def confirm_choice(choice, menu_options):
    #Confirm a valid menu selection using the assigned wording.
    print(f"You have chosen option {choice} - {menu_options[choice]}.\n")

def display_invalid_choice():
    #Inform the user that their menu choice was not valid.
    print("Invalid menu choice!. Please try again.\n")