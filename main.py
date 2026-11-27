import process
import tui
import visual

### MAIN APPLICATION ###
def application():

    # Displaying menu title at the beginning of the application.
    tui.show_title()

    # Importing all the reviews and headers. after counting the number of reviews made.
    header, reviews = process.read_csv_rows()
    process.display_load_complete(len(reviews))

    # Populate unique ranches in empty BRANCHES_OPTIONS dictionary.
    tui.unique_parks(reviews)

    while True:
        # Main menu options and returning the user selected option
        choice = tui.user_selection(tui.MAIN_MENU_OPTIONS)

        # Collect park options (A, B, C)
        list_of_parks = tui.PARKS_OPTIONS.keys()

        #-----------------------------------------------------------------------------------#
        # Below code will execute the application based on the selected menu option by user #
        #-----------------------------------------------------------------------------------#

        ## OPTION-A - View Data selection
        #--------------------------------
        if choice == "A":
            # Sub-menu selection for view data
            choice = tui.user_selection(tui.SUB_MENU_OPTION_A)

            # "A": "View Reviews by Branch(park)"
            #------------------------------------
            if choice == 'A':
                # Passing full menu to get selected option (A or B ...)
                choice = tui.user_selection(tui.PARKS_OPTIONS)

                # Checking if selected choice in the options or not
                for selected in list_of_parks:
                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        report = process.Reports(year="", park=park, location="")

                        # execute class method to run report by park
                        report.reviews_by_park()
                        print()

            # Number of Reviews by Park and Reviewer Location
            #------------------------------------------------
            elif choice == "B":
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                # Checking if selected choice in the options or not
                for selected in list_of_parks:

                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        location = tui.location_input(reviews)
                        report = process.Reports(year="", park=park, location=location)

                        # Execute class method to run report by park and location
                        report.number_of_reviews_by_park_location()
                        print()

            # Average Score per year by Park
            #-------------------------------
            elif choice == "C":
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                # Checking if selected choice in the options or not.
                for selected in list_of_parks:

                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]
                        year = tui.year(reviews)
                        report = process.Reports(year=year, park=park, location="")

                        # Execute class method to run report by park and year.
                        report.reviews_by_park_year()
                        print()

            # Average Score per Park by Reviewer Location
            #--------------------------------------------
            elif choice == "D":
               process.reviews_location_park(reviews)


        ## OPTION-B - Visualize Data
        #--------------------------
        elif choice == "B": #Visualize Data
            # Sub-menu selection for view data
            choice = tui.user_selection(tui.SUB_MENU_OPTION_B)

            # Most reviewed Parks
            #-------------------
            if choice == 'A': #Most reviewed Parks
                labels, data = visual.reviews_per_park(reviews)
                # Plotting data in pie chart
                pie_chart = visual.VisualizingData(labels=labels, data=data, park="")
                pie_chart.reviews_per_park()
                print()

            # Park Ranking by Nationality
            #---------------------------
            elif choice == 'B':
                #User input for the park
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                for selected in list_of_parks:
                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]

                        # Filtering data according the park
                        filtered_reviews = visual.reviews_for_specific_park(park=park, reviews=reviews)

                        # Passing filtered data to the function to calculate avg per location
                        labels, data = visual.reviews_park_location(filtered_reviews)

                        # Plotting data in bar chart
                        bar_chart = visual.VisualizingData(labels=labels, data=data, park=park)
                        bar_chart.reviews_per_park_location()
                        print()

            # Most Popular Month by Park
            # --------------------------
            elif choice == 'C':
                # User input for the park
                choice = tui.user_selection(tui.PARKS_OPTIONS)
                for selected in list_of_parks:
                    if choice == selected:
                        park = tui.PARKS_OPTIONS[choice]

                        # Filtering data according the park
                        filtered_reviews = visual.reviews_for_specific_park(park=park, reviews=reviews)

                        # Passing filtered data to the function per month (ignoring the year)
                        labels, data = visual.reviews_per_park_month(filtered_reviews)

                        # Plotting data in bar chart
                        bar_chart = visual.VisualizingData(labels=labels, data=data, park=park)
                        bar_chart.reviews_per_park_month()
                        print()

        ## OPTION- C - Export data (CSV, TXT, JSON)
        # -----------------------------
        elif choice == "C":  # Exporting data to a file
            choice = tui.user_selection(tui.FILE_TYPES)
            summary = process.Summary()  # Assigning summary class
            data = summary.data_process()  # calling data_process method

            if choice == 'A': # Export to txt file
                file_type = process.ExportFiles(data)
                file_type.to_txt()

            elif choice == 'B':  # Export to csv file
                file_type = process.ExportFiles(data)
                file_type.to_csv()

            elif choice == 'C':  # Export to json file
                file_type = process.ExportFiles(data)
                file_type.to_json()




        ## OPTION- X - Exit the program
        #-----------------------------
        elif choice == "X": #Exit from the menu
            break


if __name__ == "__main__":
    application()






