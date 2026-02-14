import random
import time
picks = 5
Range = 20
def start_round():
    numbers = random.sample(range(1, Range + 1), picks)
    score = 0 
    print("\nEnter 5 numbers(1-20)")
    user_numbers = []

    for turn in range(1, picks + 1):
        num = int(input(f"Enter number #{turn}: "))
        user_numbers.append(num)

    print("Starting the game")
    time.sleep(1)

    for turn in range(1, picks + 1):
        draw = numbers[turn - 1]
        print(f"\nNumber Drawn: {draw}")
        time.sleep(1)
        if draw in user_numbers:
            print("Match Found")
            score += 1
        else:
            print("Miss")
        time.sleep(1)

    print("Final Score")
    time.sleep(1)

    print(f"You matched {score} out of {picks} numbers!\n")

    if score == 5:
        print("Congrats")
    elif score >= 3:
        print("Good Round")
    else:
        print("Better luck next time")
    return score

def main():
    print("Welcome to Game ")
    tickets = int(input("Enter number of tickets: "))
    if tickets <= 0:
        print("You have no tickets.")
        return
    total_score = 0

    while tickets > 0:
        print(f"\nTickets Left: {tickets}")
        action = input("Press P to play or Q to quit: ").lower()
        if action == 'q':
            break
        elif action == 'p':
            tickets -= 1
            total_score += start_round()
        else:
            print("Invalid choice. Press P or Q only.")
    print("Game Over")
    print(f"Total Score: {total_score}")
main()