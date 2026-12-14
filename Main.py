#Imports
import pandas as pd
import matplotlib.pyplot as plt

filePath = "C:/Users/Hovan Y/Python Data Science/western-2023-match-scoring.csv"

df = pd.read_csv(filePath) #Read CSV File of Data
df = df[df["Team Number"] != 0] #Remove all rows that have a team number of 0
print(len(df), "rows loaded") #Tell the User the file was loaded

#Average Score Function based on Team Number
def averageScore(teamNumber : int) :
    teamTotal = df[df["Team Number"] == teamNumber]["Points Total"]
    return round(teamTotal.mean(), 2) #Returns the average score rounded to 2 decimal places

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
    return round(total.std(), 2) #Returns the standard deviation rounded to 2 decimal places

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

def group(stat : str, value : int) :  
    return df.groupby(stat).filter(lambda x: x[stat].mean() > value)

def filterGreatEqual(condition : int, stat : str) :
    mask = df[stat] >= condition
    big = df[mask]
    big["Team Number"].value_counts()

def filterLessEqual(condition : int, stat : str) :
    mask = df[stat] <= condition
    small = df[mask]
    small["Team Number"].value_counts()

def filterEqual(condition : int, stat : str) :
    mask = df[stat] == condition
    equal = df[mask]
    equal["Team Number"].value_counts()

def filter() :
    filterChoice = filterOptions()
    match filterChoice :
        case "1" :
            typeChoice = typeOptions("Points Total")
        case "2" :
            typeChoice = typeOptions("Points Auto W/O Climb")
        case "3" :
            typeChoice = typeOptions("Points Auto")
        case "4" :
            typeChoice = typeOptions("Points Tele-op")
        case "5" :
            typeChoice = typeOptions("Points Endgame")

def typeChoice(choice : str) :
    typeChoice = typeOptions()
    match typeChoice :
        case "1" :
            condition = int(input("Enter the minimum Points Total to filter by: "))
            filterGreatEqual(condition, choice)
        case "2" :
            condition = int(input("Enter the maximum Points Total to filter by: "))
            filterLessEqual(condition, choice)
        case "3" :
            condition = int(input("Enter the exact Points Total to filter by: "))
            filterEqual(condition, choice)

            

def filterOptions() :
    print("Filter Options:")
    print("1. Filter by Points Total")
    print("2. Filter by Points in Auto without Climb")
    print("3. Filter by Points in Auto")
    print("4. Filter by Points in Teleop")
    print("5. Filter by Points in Endgame")
    filterChoice = input("Enter your choice (1-5): ")
    return filterChoice

def typeOptions() :
    print("Filter Type Options:")
    print("1. Greater than or equal to")
    print("2. Less than or equal to")
    print("3. Equal to")
    typeChoice = input("Enter your choice (1-3): ")
    return typeChoice



def main() :
    print("Welcome to the Team Stats Program!")
    while True :
        print("\nMenu:")
        print("1. Get Team Stats")
        print("2. Compare Two Teams")
        print("3. Filter Teams")
        print("0. Exit")
        choice = input("Enter your choice (1-3): ")
        match choice : 
            case "1" :
                teamNumber = getTeamInput()
                teamStats(teamNumber)
            case "2" :
                print("Enter the first team number:")
                teamANumber = getTeamInput()
                print("Enter the second team number:")
                teamBNumber = getTeamInput()
                scatterPlot(teamANumber, teamBNumber)
            case "3" :
                print("Filter Options:")
                print("1. Filter by Points Total")
                print("2. Filter by Match Number")
                filterChoice = input("Enter your choice (1-2): ")
                match filterChoice :
                    case "1" :
                        condition = int(input("Enter the minimum Points Total to filter by: "))
                        filter(condition, "Points Total")
                    case "2" :
                        condition = int(input("Enter the minimum Match Number to filter by: "))
                        filter(condition, "Match Number")
                    case _ :
                        print("Invalid choice. Please try again.")
            case "0" :
                print("Exiting the program. Goodbye!")
            case _ :
                print("Invalid choice. Please try again.")

main()