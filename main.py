import process
import tui
# import visual

########################### MAIN APPLICATION ##############################
def application():
    #Display title of the application.
    #Calling this function from tui.py/show_title
    tui.show_title()

    #Loading reviews and display row count of data.
    #Calling this function from process.py/read_csv_rows()
    reviews = process.read_csv_rows()
    tui.display_load_complete(len(reviews))

    while True:
        #Choice is return from the tui.py/display_menu
        choice = tui.display_main_menu()
        if choice not in tui.MAIN_MENU_OPTIONS:
            #Return to main menu when entering invalid option from tui.py
            tui.display_invalid_choice()
            continue

        #Confirming the valid choice from tui.py
        tui.confirm_choice(choice, tui.MAIN_MENU_OPTIONS)

        if choice == "A": #View Data
            tui.option_view_data()
        elif choice == "B": #Visualize Data
            tui.option_visualize_data()
        elif choice == "X": #Exit from the menu
            break

if __name__ == "__main__":
    application()






