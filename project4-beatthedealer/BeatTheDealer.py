#BeatTheDealer.py

"""This program makes random numbers to simulate rolling two dice. It will show the total and
add until the total is close to 21. The user will go against a dealer and wager an amount
that is less than 100."""

import random


def roll_dice():
    die1 = random.randrange(1, 7)
    die2 = random.randrange(1, 7)
    print(f"{die1} and {die2}")
    return die1 + die2


def player_turn():
    total = 0
    print("Your turn!")
    total = roll_dice()
    print(f"Your total is: {total}")

    play_again = "R"
    while play_again == "R":
        play_again = input("Roll again or stay? (R/S)")
        play_again = play_again.upper()
        if play_again == "S":
            break
        dice_total = roll_dice()
        total += dice_total
        print(f"Your total: {total}")
        if total > 21:
            break

    return total


def dealer_turn():
    total = 0
    print("Dealer's turn!")

    # Stop rolling as soon as the dealer's total reaches 17 or higher.
    while total < 17:
        dice_total = roll_dice()
        total += dice_total
        print(f"Dealer total: {total}")

    return total


# Main program
print("WELCOME TO BEAT THE DEALER! \nStarting Balance: $100\n")

balance = 100

while balance >= 0:
    wager = int(input("Enter your wager:\n"))

    while wager < 1 or wager > balance:
        print("Invalid input")
        wager = int(input("Enter your wager:\n"))

    player_turn2 = player_turn()
    if player_turn2 > 21:
        balance -= wager
        print(f"BUST! You lose ${wager} \nYour balance: ${balance}")

    else:
        dealer_turn2 = dealer_turn()

        if player_turn2 == dealer_turn2:
            print(f"It's a tie! \nYour balance: {balance}")

        elif dealer_turn2 > 21 or player_turn2 > dealer_turn2:
            balance += wager
            print(f"YOU WIN! \nYour balance: ${balance}")

        elif dealer_turn2 > player_turn2:
            balance -= wager
            print(f"You lose ${wager} \nYour balance: ${balance}")

    if balance <= 0:
        break

    round1 = input("Play another round? (Y/N)")
    if round1.upper() == "Y":
        balance = balance
    elif round1.upper() == "N":
        break

print("GAME OVER!")
print(f"Final balance: ${balance}")
print("Thanks for playing!")
