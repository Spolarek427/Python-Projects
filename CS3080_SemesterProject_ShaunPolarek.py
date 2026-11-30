#Import random module
import random

#Import from rich package for clean outputs
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

#Initialize the console
console = Console()

#A class representing the user's set of dice. They can be rolled and the results are stored in a list.
#The list can be analyzed to determine how often each face was rolled
class DiceSet:
    def __init__(self, num_dice, num_sides):
        self.num_dice = num_dice
        self.num_sides = num_sides
        self.all_rolls = []

    def roll(self):
        #Initiates an empty list for roll results
        results = []
        
        #Roll a random number between 1 and sides for each die
        for i in range(self.num_dice):
            results.append(random.randint(1, self.num_sides))

        #Adds the new results list to the end of the cumulative rolls list
        self.all_rolls.extend(results)
        
        #Return list of results
        return results

    #Counts how many times a specific face was rolled
    def get_count(self, face):
        return self.all_rolls.count(face)

#Function that checks the validity of numbers provided by user
#Asks for new input if invalid input is given
#Returns the valid input to be stored
def get_valid_numbers(prompt, minimum):
    #Runs until valid input is given
    while True:
        #Stores user input
        user_num = Prompt.ask(f"[purple4]{prompt}[/purple4]")
        print()

        #Runs tests if user input is a number
        try:
            user_num = int(user_num)
            if user_num >= minimum:
                return user_num
            else:
                console.print(f"[bold red]Invalid Number. {minimum} is the minimum[/bold red]")
        #Asks for new input if a number is not given
        except ValueError:
            console.print(f"[bold red]Invalid Input. Must be a number. {minimum} is the minimum[/bold red]")

#A function that displays each roll, total sum of rolls, and roll statistics
def display_results(results, dice_set):
    #Builds the individual rolls table with a die and roll column
    rolls_table = Table(title="Individual Rolls")
    rolls_table.add_column("Die", style="purple4")
    rolls_table.add_column("Roll", style="slate_blue3")

    #Adds each die and its result to the individual rolls table
    for die_num, roll in enumerate(results, start=1):
        rolls_table.add_row(f"Die {die_num}", str(roll))

    #Adds the total sum section to the end of the individual rolls table
    rolls_table.add_section()
    rolls_table.add_row("[bold]Total Sum[/bold]", f"[bold orange1]{sum(results)}[/bold orange1]")

    #Prints the individual rolls table and total sum
    console.print(rolls_table)
    print()

    #Stores the total rolls performed
    total_rolls = len(dice_set.all_rolls)

    #Builds the cumulative rolls statistics and histogram table
    stats_table = Table(title=f"Roll Statistics & Histogram\n({total_rolls} Total Rolls)")
    stats_table.add_column("Face", style="purple4", justify="right")
    stats_table.add_column("Count", style="purple3", justify="right")
    stats_table.add_column("Share %", style="slate_blue3", justify="right")
    stats_table.add_column("Histogram", style="orange1")

    #Accounts for large dice numbers; Keeps the histogram within the bounds of the table
    max_bar_width = 20
    max_count = 0
    for face in range(1, dice_set.num_sides + 1):
        count = dice_set.get_count(face)
        if count > max_count:
            max_count = count

    #Statistics tracker
    for face in range(1, dice_set.num_sides + 1):
        #Counts the number of times each face was rolled
        count = dice_set.get_count(face)
        #Calculates the percentage of rolls that face represents
        percentage = (count / total_rolls) * 100

        #Adjusts histogram bar lengths to fit the table
        if max_count > max_bar_width:
            bar_length = round((count / max_count) * max_bar_width)
        else:
            bar_length = count

        #Builds the histogram
        bar = "█" * bar_length
        #Builds the entire table
        stats_table.add_row(str(face), str(count), f"{percentage:.1f}%", bar)

    #Displays the table
    console.print(stats_table)
    print()

def main():
    #Output header
    console.print(
        Panel(
                "[orange1]D I C E   R O L L I N G   S I M U L A T O R[/orange1]", 
                border_style="hot_pink3", 
                padding=(1, 4), 
                expand=False
        )
    )

    #Calls input validity checker on both number of dice and number of sides
    num_dice = get_valid_numbers("Enter the number of dice", minimum=1)
    num_sides = get_valid_numbers("Enter the number of sides", minimum=2)

    #Create a dice set
    current_dice = DiceSet(num_dice, num_sides)

    #Runs the program until the user quits
    while True:
        #Calls dice_roller and adds the results to the cumulative results list
        results = current_dice.roll()

        #Calls display_results to display the individual rolls, total sum, and cumulative statistics
        display_results(results, current_dice)

        #After simulating, asks the user if they would like to roll their dice again. Otherwise, ends the program
        again = Prompt.ask(
            "[bold orange1]Roll again?[/bold orange1]",
            choices=["y", "n", "yes", "no"],
            default="y",
            case_sensitive=False
        ).lower()

        #End the simulator if the user enters "n" or "no"
        if again == "n" or again == "no":
            break

        console.clear()

#Main call
if __name__ == "__main__":
    main()