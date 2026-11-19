import process
import tui
# import visual

########################### MAIN APPLICATION ##############################
def application():
    #Display title of the application.
    #Calling this function from tui.py/show_title
    tui.show_title()

    #Importing header and data of reviews
    header, reviews = process.read_csv_rows()

    #Display reviews count
    process.display_load_complete(len(reviews))

    # Populate unique ranches in empty BRANCHES_OPTIONS dictionary
    tui.unique_branches(reviews)


    while True:
        #Main menu options
        main_menu = tui.MAIN_MENU_OPTIONS

        #User selected option from the main menu options
        choice = tui.user_selection(main_menu)

        #Below code will execute the program based on the selected menu option by user
        #-----------------------------------------------------------------------------

        ## OPTION-A - View Data selection
        if choice == "A":
            option_a = tui.SUB_MENU_OPTION_A

            # User selected option from the sub menu options
            choice = tui.user_selection(option_a)

            if choice == "A":
                branches_list = tui.BRANCHES_OPTIONS

                #Calling display branch menu to create the branch menu
                choice = tui.user_selection(branches_list)

                #Confirming the selection is in the branch options
                tui.confirm_choice(choice, branches_list)




        ## OPTION-B #############
        elif choice == "B": #Visualize Data
            pass

        ## OPTION-C ##############
        elif choice == "X": #Exit from the menu
            break


if __name__ == "__main__":
    application()






