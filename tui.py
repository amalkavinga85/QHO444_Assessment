"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""

TITLE= "Disneyland Review Analyser"

def show_title():
    #Display the title of the application
    dashes = len(TITLE) * "-"
    print(dashes)
    print(TITLE)
    print(dashes)
    print()

def display_load_complete(row_count):
    print("The dataset has finished loading.")
    print(f"There are {row_count} rows in the dataset.")