import random

print("WELCOME TO BITROLL 100!")
input("Press any key to continue...")

# saves the user's name to make it feel more nice?

username = input("Enter your username: ").lower()

user_sum = 0
computer_sum = 0

while (user_sum<100) or (computer_sum<100):
    print("\n\n--------User's turn!--------\n\n")
    print("Rolling The Dice.....")
    user_dice_result = random.randint(1,6)
    user_sum += user_dice_result
    print(f"The dice result is {user_dice_result}.\nUser's current score : {user_sum}\nComputer's current score : {computer_sum}")
    if user_sum>=100:
        break
    print("\n\n--------Computer's turn!--------\n\n")
    print("Rolling The Dice.....")
    computer_dice_result = random.randint(1,6)
    computer_sum += computer_dice_result
    print(f"The dice result is {computer_dice_result}.\nUser's current score : {user_sum}\nComputer's current score : {computer_sum}\n")
    input("Press any key to continue to Next Round...")

if user_sum>=100:
    print(f"Congratulations {username}! You won.")
else:
    print(f"Uh oh! {username}, you lost to the computer.")

# This is a simple terminal-based game where you and computer compete against each other by rolling the dice. Whoever reaches 100 first, wins.
#thats all