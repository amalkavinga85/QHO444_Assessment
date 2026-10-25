
"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualizing information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualization should be done in the module 'visual'
"""
import csv

import process
import tui
# import process
# import visual
def application():

    #Display title of the application
    title = tui.header_title()
    print(title)

    #Loading reviews
    reviews = process.read_csv_rows()
    print("Finished reading the dataset.")
    print(f"The dataset contains {len(reviews)} rows (excluding the header).")



if __name__ == "__main__":
    application()






