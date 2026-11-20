import process
import tui
from tui import Reports
# import visual

########################### MAIN APPLICATION ##############################
def application():

    #Displaying menu title at the beginning of the application.
    tui.show_title()

    #Importing all the reviews and headers. after counting the number of reviews made.
    header, reviews = process.read_csv_rows()
    process.display_load_complete(len(reviews))

    #Populate unique ranches in empty BRANCHES_OPTIONS dictionary.
    tui.unique_branches(reviews)

    while True:
        #Main menu options and returning the user selected option
        main_menu = tui.MAIN_MENU_OPTIONS
        choice = tui.user_selection(main_menu)

        #Below code will execute the program based on the selected menu option by user.
        #-----------------------------------------------------------------------------
        ## OPTION-A - View Data selection
        if choice == "A":
            option_a = tui.SUB_MENU_OPTION_A
            tui.user_selection(option_a)

            ##########IF A ################################################## OPTION A NEED TO BE UPDATED
            #Calling display branch menu to create the branch menu.
            unique_branches = tui.BRANCHES_OPTIONS
            choice = tui.user_selection(unique_branches)

            #Sub menu selections in the
            options = unique_branches.keys()
            for selected in options:
                if choice == selected:
                    location = unique_branches[choice]
                    report = Reports("", "", location= location)
                    report.reviews_by_park()
                    print() #Printing new line after the data previewed.

            ##########IF B ################################################## OPTION A NEED TO BE UPDATED

        ##OPTION-B - Visualize Data
        elif choice == "B": #Visualize Data
            pass

        ##OPTION- X - Exit the program
        elif choice == "X": #Exit from the menu
            break


if __name__ == "__main__":
    application()






