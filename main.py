import process
import tui
from tui import Reports
# import visual

########################### MAIN APPLICATION ##############################
def application():

    """Displaying menu title at the beginning of the application"""
    tui.show_title()

    """Importing all the reviews and headers. after counting the number of reviews made"""
    header, reviews = process.read_csv_rows()
    process.display_load_complete(len(reviews))

    """
    Populate unique ranches in empty BRANCHES_OPTIONS dictionary.
    """
    tui.unique_branches(reviews)

    while True:
        #Main menu options and returning the user selected option
        main_menu = tui.MAIN_MENU_OPTIONS
        choice = tui.user_selection(main_menu)

        """
        Below code will execute the program based on the selected menu option by user
        """

        ## OPTION-A - View Data selection
        if choice == "A":
            option_a = tui.SUB_MENU_OPTION_A
            choice = tui.user_selection(option_a)

            """
            Calling display branch menu to create the branch menu, 
            confirming the selection is in the branch options
            """
            unique_branches = tui.BRANCHES_OPTIONS
            choice = tui.user_selection(unique_branches)

            keys_values = unique_branches.keys()
            for key in keys_values:
                if choice == key:
                    location = unique_branches[choice]
                    report = Reports("", "", location= location)
                    report.reviews_by_park()
                    print()



        ## OPTION-B #############
        elif choice == "B": #Visualize Data
            pass

        ## OPTION-C ##############
        elif choice == "X": #Exit from the menu
            break


if __name__ == "__main__":
    application()






