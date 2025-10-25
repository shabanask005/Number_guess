# Number guessing.
# 1. Error Handling
# import random
#
# computer_guess = random.randint(1,10)
# attempts = 0
#
# print("Welcome to the Number Guessing Game!")
# print("I'm thinking of a number between 1 t 10.\n")
# while True:
#     try:
#
#         user_guess = int(input("Enter the guessing number: "))
#         attempts +=1
#         if user_guess == computer_guess:
#             print(f"Congratulation, You Won the Game in {attempts} attempts!")
#             break
#         elif user_guess < computer_guess:
#             print("Too low! Try a higher number.")
#         else:
#
#             print("Too high! Try a lower number")
#     except ValueError:
#         print("Invalid number, please enter between 1 to 10.")
# 2. Function
# import random
#
#
# def number_guess():
#     """ A Simple number guessing game """
#     comp_guess= random.randint(1,10)
#     attempt = 0
#     print("Welcome to the Number Guessing Game!")
#     print("I'm thinking a number between 1 to 10")
#     while True:
#         try:
#             usr_guess = int(input("Enter your guessing number: "))
#             attempt +=1
#             if usr_guess == comp_guess:
#                 print(f"Congratulation, you won a game in {attempt} attempts!")
#                 break
#             elif usr_guess < comp_guess:
#                 print("Too Low!, Try again.")
#             else:
#                 print("Too High!, Try again.")
#         except ValueError:
#             print("Invalid number, please enter between 1 to 10.")
# # Run the game
# if __name__ == "__main__":
#     number_guess()
# import random
# # 3. File I/O
# from datetime import datetime
# def save_result(attempts):
#     """ Save game result to a File """
#     with open("save_result.txt","a")as file:
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#         file.write(f"Game played on {timestamp} - Attempts {attempts}\n")
# def numer_guess():
#     comp_guess = random.randint(1,10)
#     attempt =0
#     print("Welcome to Number Guessing Game....")
#     print("I'm thinking number between 1 to 10.")
#     while True:
#         try:
#             usr_guess = int(input("Enter the Guessing number: "))
#             attempt += 1
#             if usr_guess == comp_guess:
#                 print(f"Congratulation, you won a game in {attempt} attempts!")
#                 break
#             elif usr_guess< comp_guess:
#                 print("Too Low! Try again.")
#             else:
#                 print("Too High!, Try again.")
#         except ValueError:
#             print("Invalid number. Please enter between 1 to 10.\n")
# if __name__ == "__main__":
#     numer_guess()
# 4. Replay option
import random
def number_guess():
    comp_guess =random.randint(1,10)
    attempt = 0
    print("I'm thinking a number between 1 to 10.")
    while True:
        try:
            usr_guess = int(input("Enter Guessing number: "))
            attempt +=1
            if usr_guess == comp_guess:
                print(f"Congratulation! you won in {attempt} attempts\n ")
                return attempt
            elif usr_guess < comp_guess:
                print("Too Low!, Try again.")
            else:
                print("Too High!, Try again.")
        except ValueError:
            print("Invalid number please enter between 1 to 10 ")
def main():
    print("=" * 40)
    print("Welcome to Number Guessing Game!!!!!")
    print("=" * 40)
    while True:

            number_guess()
            play_again = input("\nDo you want to play(yes/no):").lower()
            if play_again != 'yes':
                print("Thank you for playing! Good bye")
                break
if __name__ == "__main__":
    main()

