#PlayPig.py


"""This program allows multiple players to compete in a modified game of pig. The goal is to reach 100 points or more in as few rolls as possible."""


import random

def roll_dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    if die1 == 1 and die2 == 1:
        print(f"You rolled a {die1} and a {die2}. You lose!")
        return -1
    
    elif die1 == 6 and die2 == 6:
        print(f"You rolled a {die1} and a {die2}. Double sixes! Points earned: 24")
        return 24
    
    else:
        points = die1 + die2
        print(f"You rolled a {die1} and a {die2}. Points earned: {points}")

        return points
    
def play_pig():
    
    roll_history = []
    total = 0
    
    while total < 100:
       choice = input("Press ENTER to roll or type STOP:")
       choice = choice.upper()
       if choice == 'STOP':
           break
       outcome = roll_dice()
      if outcome == -1:
           break
       roll_history += [outcome]
       total += outcome
       print(f"Your total is {total}.")
     
       if total >= 100:
           print("You reached 100!")
           return roll_history
    if total < 100:
           return[]
       
# main program

print("Welcome to PlayPig!")
player = []
num_players = int(input("How many players?"))
counter = 0
player = []

while num_players < 2:
    print("You need at least 2 players. Try again.")
    num_players = int(input("How many players?"))   


while counter < num_players:
    player_name = input(f"Enter player {counter + 1} name:")
    player += [player_name]
    counter += 1
player_results = []
    
for i in range(len(player)):
    print(f"\n{player[i].upper()}, it's your turn!")
    result = play_pig()
    player_results += [result]
print("\nRESULTS:")
num_rolls = []
winner = []

for i in range(len(player)):
    if player_results[i] != []:
        num_rolls += [len(player_results[i])]
        
    else:
        num_rolls += [100]
winner = min(num_rolls)
winner_name = num_rolls.index(winner)

for i in range(len(player)):
    if player_results[i] == []:
        print(f"{player[i].upper()}: Did not win.")
        
    else:
        print(f"{player[i].upper()}: {player_results[i]}")
        
if winner == 100:
    print("No winner this game.")

elif len(num_rolls) > 1 and num_rolls.count(winner) > 1:
    tied_players = []

    for i in range(len(player)):
        if num_rolls[i] == winner:
            tied_players += [player[i].upper()]

    print(f"{' and '.join(tied_players)} tie.")

else:
    print(f"The winner is {player[winner_name].upper()} in {winner} rolls.")
