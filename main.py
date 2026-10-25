
"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualizing information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualization should be done in the module 'visual'
"""
import process
import tui
# import visual
def application():

    #Display title of the application
    tui.show_title()

    #Loading reviews and display row count of data
    reviews = process.read_csv_rows()
    tui.display_load_complete(len(reviews))


if __name__ == "__main__":
    application()






