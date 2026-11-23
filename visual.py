import matplotlib.pyplot as plt

def reviews_per_park(reviews):
    #All the parks
    parks = []
    # Collecting total reviews per park
    total_reviews_park = {}

    #Adding unique parks to the list
    for row in reviews:
        if row[-1] not in parks:
            parks.append(row[-1])

    #Calculating total reviews per park
    for park in parks:
        total_reviews = 0
        for row in reviews:
            if row[-1] == park:
                total_reviews += int(row[1])

        # Adding total reviews per park to the dictionary
        total_reviews_park[park.replace("_", " ")] = total_reviews

    #labels and data to generate the chart
    labels = list(total_reviews_park.keys())
    data = list(total_reviews_park.values())

    return labels, data


def reviews_for_specific_park(park, reviews):
    #Filtering data based on user selected park
    park_reviews = []
    for row in reviews:
        if row[-1] == park:
            park_reviews.append(row)
    return park_reviews


def reviews_park_location(filtered_data):
    locations = []
    # Creating list for the all the unique locations
    for review in filtered_data:
        location = review[-2]
        if location not in locations:
            locations.append(location)

    # Reviews per park and location
    avg_reviews_location = {}
    for location in locations:

        number_of_reviews = 0
        total_reviews = 0
        for row in filtered_data:
            # Calculating average for the reviews
            if row[-2] == location:
                total_reviews += int(row[1])
                number_of_reviews += 1

        average = total_reviews / number_of_reviews
        avg_reviews_location[location] = average

    # Sorting reviews descending order
    sorted_averages = dict(sorted(avg_reviews_location.items(), key=lambda x: x[1], reverse=True)[:10])

    # labels and data to generate the chart
    labels = list(sorted_averages.keys())
    data = list(sorted_averages.values())

    return labels, data

class VisualizingData:
    def __init__(self, labels, data, park):
        self.labels = labels
        self.data = data
        self.park = park

    def reviews_per_park(self):
        plt.figure(figsize=(8, 6))
        plt.pie(self.data, labels=self.labels, shadow=True, autopct="%1.1f%%", startangle=90)

        title = "REVIEWS PER PARK"
        text = (len(title)- 4) * "="
        plt.title(f"{title}\n{text}")
        plt.legend(self.labels)

        plt.tight_layout()
        plt.show()

    def reviews_per_park_location(self):

        title = f"REVIEWS PER PARK LOCATION - {self.park.upper().replace("_", " ")}"
        x = self.labels
        y = self.data
        plt.figure(figsize=(10, 6))
        bars = plt.bar(x, y)

        plt.title(f"{title}")
        plt.xlabel("Locations")
        plt.ylabel("Average Reviews")
        plt.xticks(rotation=90)
        plt.bar_label(bars, fmt="%.2f", label_type="center", color="white")

        plt.tight_layout()
        plt.show()













