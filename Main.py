#Imports
from matplotlib.pylab import choice
import pandas as pd
import matplotlib.pyplot as plt

#Read CSV File of Data
df = pd.read_csv("C:/Users/Hovan Y/Python Data Science/western-2023-match-scoring.csv")

#Remove all rows that have a team number of 0
df = df[df["Team Number"] != 0]

#Tell the User the file was loaded
print(len(df), "rows loaded")

#Average Score Function based on Team Number
def averageScore(teamNumber : int) :
    teamTotal = df[df["Team Number"] == teamNumber]["Points Total"]
    return round(teamTotal.mean(), 2)

#Scatter Plot Function to compare two teams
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

#Standard Deviation Function based on Team Number
def standardDeviation(teamNumber : int) :
    total = df[df["Team Number"] == teamNumber]["Points Total"]
    return round(total.std(), 2)

#Display Team Stats Function based on Team Number
def teamStats(teamNumber : int) :
    print("Team", teamNumber, "Stats")
    avg = averageScore(teamNumber)
    stdDev = standardDeviation(teamNumber)
    print("Average Score : ", f"{avg:.2f}")
    print("Average Range : ", f"{avg - stdDev:.2f}" " to " f"{avg + stdDev:.2f}")
    print("Highest Score : ", f"{df[df['Team Number'] == teamNumber]['Points Total'].max()}")
    print("Lowest Score : ", f"{df[df['Team Number'] == teamNumber]['Points Total'].min()}")

#Get Team Input Function to ensure valid team number is entered
def getTeamInput() :
    while True :
        try :
            teamNumber = int(input("Enter a Team Number : "))
            if teamNumber in df["Team Number"].values :
                return teamNumber
            else :
                print("Team Number not found. Please try again.")
        except ValueError :
            print("Invalid input. Please enter a valid team number.")

def main() :
    print("Welcome to the Team Stats Program!")
    while True :
        print("\nMenu:")
        print("1. Get Team Stats")
        print("2. Compare Two Teams")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1' :
            teamNumber = getTeamInput()
            teamStats(teamNumber)
        elif choice == '2' :
            teamANumber = getTeamInput()
            teamBNumber = getTeamInput()
            scatterPlot(teamANumber, teamBNumber)
        elif choice == '3' :
            print("Exiting the program. Goodbye!")
            break
        else :
            print("Invalid choice. Please try again.")

main()