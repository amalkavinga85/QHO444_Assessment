import process
import tui
from tui import Reports
from visual import VisualizingData

### MAIN APPLICATION ###
def application():

    #Displaying menu title at the beginning of the application.
    tui.show_title()

    #Importing all the reviews and headers. after counting the number of reviews made.
    header, reviews = process.read_csv_rows()
    process.display_load_complete(len(reviews))

    #Populate unique ranches in empty BRANCHES_OPTIONS dictionary.
    tui.unique_parks(reviews)

    while True:
        #Main menu options and returning the user selected option
        choice = tui.user_selection(tui.MAIN_MENU_OPTIONS)

        # Collect park option (A, B, C)
        list_of_parks = tui.PARKS_OPTIONS.keys()
        # ---------------------------------------------

                #Below code will execute the application based on the selected menu option by user.
        #-----------------------------------------------------------------------------
        ## OPTION-A - View Data selection
        if choice == "A":
            # Sub-menu selection for view data
            choice = tui.user_selection(tui.SUB_MENU_OPTION_A)

            if choice == 'A': #"A": "View Reviews by Branch(park)"
                #Passing full menu to get selected option (A or B ...)
                choice = tui.user_selection(tui.PARKS_OPTIONS)

                #Checking if selected choice in the options or not
                for selected in list_of_parks:
                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        report = Reports(year="", park=park, location="")

                        # execute class method to run report by park
                        report.reviews_by_park()
                        print()

            elif choice == "B": #Number of Reviews by Park and Reviewer Location
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                # Checking if selected choice in the options or not
                for selected in list_of_parks:

                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        location = tui.location_input(reviews)
                        report = Reports(year="", park=park, location=location)

                        #Execute class method to run report by park and location
                        report.number_of_reviews_by_park_location()
                        print()

            elif choice == "C": #Average Score per year by Park
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                #Checking if selected choice in the options or not.
                for selected in list_of_parks:

                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        year = tui.year(reviews)
                        report = Reports(year=year, park=park, location="")

                        #Execute class method to run report by park and year.
                        report.reviews_by_park_year()
                        print()

            elif choice == "D":  #Average Score per Park by Reviewer Location
                pass

        ##OPTION-B - Visualize Data
        elif choice == "B": #Visualize Data
            # Sub-menu selection for view data
            choice = tui.user_selection(tui.SUB_MENU_OPTION_B)

            if choice == 'A': #Most reviewed Parks
                reviews = VisualizingData(header=header, reviews=reviews)
                reviews.reviews_per_park()

            elif choice == 'B': #Park Ranking by Nationality
                #User input for the park
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                for selected in list_of_parks:
                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]



        ##OPTION- X - Exit the program
        elif choice == "X": #Exit from the menu
            break


if __name__ == "__main__":
    application()






