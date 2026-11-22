from dataclasses import replace

import matplotlib.pyplot as plt
from numpy.ma.core import append, size


class VisualizingData:
    def __init__(self, header, reviews):
        self.header = header
        self.reviews = reviews

    def reviews_per_park(self):
        #All the parks
        parks = []

        #Collecting total reviews per park
        total_reviews_park = {}

        #Adding unique parks to the list
        for row in self.reviews:
            if row[-1] not in parks:
                parks.append(row[-1])

        #Calculating total reviews per park
        for park in parks:
            total_reviews = 0
            for row in self.reviews:
                if row[-1] == park:
                    total_reviews += int(row[1])

            #Adding total reviews per park to the dictionary
            total_reviews_park[park.replace("_", " ")] = total_reviews

        #Creating pie chart from the total_reviews_park
        parks = list(total_reviews_park.keys())
        reviews = list(total_reviews_park.values())

        #Chart heading
        title = "REVIEWS PER BRANCH"
        text = (len(title)- 4) * "="
        plt.title(f"{title}\n{text}")

        #Highest value of the reviews will be slightly out from the pie
        explode = []
        for i in reviews:
            if i == max(reviews):
                explode.append(0.05)
            else:
                explode.append(0)

        plt.pie(reviews, labels=parks, explode= explode, shadow=True)
        plt.legend(parks)

        plt.show()

    def reviews_per_park_location(self, park):
        reviews = []
        total_reviews_location = {}
        for row in self.reviews:
            if row[-1] == park:
                location = row[-2]