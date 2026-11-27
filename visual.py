import matplotlib.pyplot as plt
import tui


def reviews_per_park(reviews):  # Visualizing data according to the park
    # All the parks
    parks = []

    total_reviews_park = {}  # Collecting total reviews per park
    for row in reviews:  # Adding unique parks to the list
        if row[-1] not in parks:
            parks.append(row[-1])

    for park in parks:  # Calculating total reviews per park
        total_reviews = 0
        for row in reviews:
            if row[-1] == park:
                total_reviews += int(row[1])

        # Adding total reviews per park to the dictionary
        total_reviews_park[park.replace("_", " ")] = total_reviews

    # Labels and Data for the graph
    labels = list(total_reviews_park.keys())
    data = list(total_reviews_park.values())

    return labels, data


# Filtering data according to the user selected park
def reviews_for_specific_park(park, reviews):
    # Filtering data based on user selected park
    park_reviews = []
    for row in reviews:
        if row[-1] == park:
            park_reviews.append(row)
    return park_reviews


# Visualizing data according to the park and location
def reviews_park_location(filtered_data):

    locations = []
    # Creating list for the all the unique locations
    for review in filtered_data:
        location = review[-2]
        if location not in locations:
            locations.append(location)

    avg_reviews_location = {}  # Reviews per park and location
    for location in locations:

        number_of_reviews = 0
        total_reviews = 0
        for row in filtered_data:
            if row[-2] == location:
                total_reviews += int(row[1])
                number_of_reviews += 1

        # Calculating average for the reviews
        average = total_reviews / number_of_reviews
        avg_reviews_location[location] = average

    # Sorting reviews descending order
    sorted_averages = dict(
        sorted(avg_reviews_location.items(), key=lambda x: x[1], reverse=True)[:10])

    # Labels and Data for the graph
    labels = list(sorted_averages.keys())
    data = list(sorted_averages.values())

    return labels, data


# Visualizing data according to the park and month
def reviews_per_park_month(filtered_data):
    reviews_by_month = {}

    for month_no, month_name in tui.MONTHS.items():

        total_reviews = 0
        number_of_reviews = 0
        for row in filtered_data:
            if row[2] != "missing":  # Excluding missing values in month column
                # Month value from the filtered data by park
                if int(row[2].split("-")[1]) == month_no:
                    total_reviews += float(row[1])
                    number_of_reviews += 1

        average = total_reviews / number_of_reviews
        reviews_by_month[month_name[:3]] = round(average, 2)

    # Labels and Data for the graph
    labels = list(reviews_by_month.keys())
    data = list(reviews_by_month.values())
    return labels, data


# VISUALIZING DATA ACCORDING TO THE MENU CHOICE
# ---------------------------------------------
class VisualizingData:
    def __init__(self, labels, data, park):
        self.labels = labels
        self.data = data
        self.park = park

    def reviews_per_park(self):  # Plotting data into the pie chart
        title = "NUMBER OF REVIEWS FOR EACH PARK"
        plt.figure(figsize=(8, 6))
        new_labels = [f'{l} [{s}]' for l, s in zip(self.labels, self.data)]

        plt.pie(self.data, labels=new_labels, shadow=True,
                autopct="%0.2f%%", startangle=90)

        plt.title(title)
        plt.legend(self.labels)
        plt.tight_layout()
        plt.show()

    # Plotting data into the bar chart (Avg. reviews, park, location)
    def reviews_per_park_location(self):

        title = f"AVERAGE REVIEWS PER LOCATIONS - {self.park.upper().replace("_", " ")} "
        x = self.labels
        y = self.data
        plt.figure(figsize=(10, 6))
        bars = plt.bar(x, y)

        plt.title(f"{title}")
        plt.xlabel("Locations")
        plt.ylabel("Average Reviews")
        plt.xticks(rotation=45)
        plt.bar_label(bars, fmt="%.2f", label_type="center", color="white")
        plt.tight_layout()
        plt.show()

    # Plotting data into the bar chart (Avg. reviews, park, month)
    def reviews_per_park_month(self):
        title = f"AVERAGE REVIEWS PER MONTH FOR THE {self.park.upper().replace("_", " ")}"
        x = self.labels
        y = self.data
        plt.figure(figsize=(12, 8))
        bars = plt.bar(x, y)

        plt.title(f"{title}")
        plt.xlabel("Months")
        plt.ylabel("Average Reviews")
        plt.bar_label(bars, fmt="%.2f", label_type="center", color="white")
        plt.tight_layout()
        plt.show()
