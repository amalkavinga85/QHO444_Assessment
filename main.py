
"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualizing information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualization should be done in the module 'visual'
"""
import csv
import tui
# import process
# import visual
def application():

    title = tui.header_title()
    print(title)
    with open("disneyland_reviews.csv") as csv_file:
        csv_reader = csv.reader(csv_file)
        for values in csv_reader:
            pass
            # print(values)


if __name__ == "__main__":
    application()






