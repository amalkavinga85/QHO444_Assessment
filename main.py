import process
import tui
# import visual

def option_view_data():
    #Display the View Data sub-menu and receive the user's choice.
    choice = tui.display_sub_main_menu()

    if choice in tui.SUB_MENU_DATA_OPTIONS:#Validation the input choice
        tui.confirm_choice(choice, tui.SUB_MENU_DATA_OPTIONS)
    else:
        tui.display_invalid_choice()

def option_visualise_data():
   #Display the Visualize Data sub-menu and receive the user's choice.
    choice = tui.display_visualize_menu()

    if choice in tui.VISUALISE_OPTIONS: # Validation the input choice
        tui.confirm_choice(choice, tui.VISUALISE_OPTIONS)
    else:
        tui.display_invalid_choice()

#|||||||||||||||||||||||||||||||| MAIN APPLICATION ||||||||||||||||||||||||||||||||
def application():
    #Display title of the application.
    tui.show_title()

    #Loading reviews and display row count of data.
    reviews = process.read_csv_rows()
    tui.display_load_complete(len(reviews))

    while True:
        choice = tui.display_main_menu()
        if choice not in tui.MAIN_MENU_OPTIONS:
            tui.display_invalid_choice()
            continue
        #Return to main menu when entering invalid option
        tui.confirm_choice(choice, tui.MAIN_MENU_OPTIONS)

        if choice == "A": #View Data
            option_view_data()
        elif choice == "B": #Visualize Data
            option_visualise_data()
        elif choice == "X": #Exit from the menu
            break

if __name__ == "__main__":
    application()






