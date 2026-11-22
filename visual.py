from dataclasses import replace

import matplotlib.pyplot as plt
from numpy.ma.core import append, size


class VisualizingData:
    def __init__(self, header, reviews):
        self.header = header
        self.reviews = reviews

    def reviews_per_branch(self):
        #All the branches
        branches = []

        #Collecting total reviews per branch
        total_reviews_branch = {}

        #Adding unique branches to the list
        for row in self.reviews:
            if row[-1] not in branches:
                branches.append(row[-1])

        #Calculating total reviews per branch
        for branch in branches:
            total_reviews = 0
            for row in self.reviews:
                if row[-1] == branch:
                    total_reviews += int(row[1])

            #Adding total reviews per branch to the dictionary
            total_reviews_branch[branch.replace("_", " ")] = total_reviews

        #Creating pie chart from the total_reviews_branch
        branches = list(total_reviews_branch.keys())
        reviews = list(total_reviews_branch.values())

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

        plt.pie(reviews, labels=branches, explode= explode, shadow=True)
        plt.legend(branches)

        plt.show()

    def reviews_per_branch_location(self, branch):
        reviews = []
        total_reviews_location = {}
        for row in self.reviews:
            if row[-1] == branch:
                location = row[-2]