#Imports
import pandas as pd
import matplotlib.pyplot as plt

#Read CSV File of Data
df = pd.read_csv("C:/Users/Hovan Y/Python Data Science/western-2023-match-scoring.csv")

#Remove all rows that have a team number of 0
df = df[df["Team Number"] != 0]

#Tell the User the file was loaded
print(len(df), "rows loaded")


def averageScore(teamNumber : int) :
    teamTotal = df[df["Team Number"] == teamNumber]["Points Total"]
    return round(teamTotal.mean(), 1)

print(averageScore(5024))
print(averageScore(1285))

def scatterPlot(teamANumber : int, teamBNumber : int) :
    teamA = df[df["Team Number"] == teamANumber]["Points Total"]
    teamB = df[df["Team Number"] == teamBNumber]["Points Total"]
    plt.figure(figsize=(9, 2.5))
    plt.scatter(teamA, [0] * len(teamA), s=90, alpha=0.6, label=teamA)
    plt.scatter(teamB, [1] * len(teamB), s=90, alpha=0.6, label=teamB)
    plt.plot([teamA.mean()] * 2, [-0.25, 0.25], color="black", linewidth=3)
    plt.plot([teamB.mean()] * 2, [0.75, 1.25], color="black", linewidth=3)
    plt.yticks([0, 1], [teamANumber, teamBNumber])
    plt.xlabel("Points in one match")
    plt.show()

# scatterPlot(1285, 5024)

def standardDeviation(teamNumber : int) :
    total = df[df["Team Number"] == teamNumber]["Points Total"]
    return round(total.std(), 1)



