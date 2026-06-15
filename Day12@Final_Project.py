# # Guessing NUmber Game
# import random
# from Title import title_ascii
# display = title_ascii

# def guess_num():
#   print(display)
#   print("Welcome to the Number Guessing Game!")
#   print("I am thinking of a number between 1 and 100")

#   number_to_guess = random.randint(1, 101)
#   number_of_remaining_guesses  = 0

#   valid_level = False
#   while not valid_level:
#     print("Enter nothing other than 'Hard' or 'Easy' ")
#     difficulty_level = input("Enter the Level of Difficulty you want to Play at: Type 'easy' or 'Hard': ").strip().lower()
#     if difficulty_level == "hard" or difficulty_level == "easy":
#       valid_level = True

#   if difficulty_level == 'easy':
#     number_of_remaining_guesses = 10 
#     print(f"You have {number_of_remaining_guesses} remaining to guess the number")
#   elif difficulty_level == 'hard':
#     number_of_remaining_guesses= 5
#     print(f"You have {number_of_remaining_guesses} remaining to guess the number")

#   run_out_of_guesses = False
#   user_guess = int(input("Make a guess: ").strip())
#   while not run_out_of_guesses: 
#     if number_of_remaining_guesses == 1:
#       print(f"You've run out of guesses, You loose! The actual number to guess was {number_to_guess}")
#       run_out_of_guesses = True
#     else:
#       if user_guess == number_to_guess:
#         print(f"You got it. {user_guess} is indeed the number to guess!")
#         run_out_of_guesses = True
#       elif user_guess < number_to_guess:
#         print("Too Low: ")
#         number_of_remaining_guesses -= 1
#         print(f"You have {number_of_remaining_guesses} remaining to guess the number")
#       elif user_guess > number_to_guess:
#         print("Too High")
#         number_of_remaining_guesses -= 1
#         print(f"You have {number_of_remaining_guesses} remaining to guess the number")
#       user_guess = int(input("Guess Again: ").strip())
        

#   play_again_quest = input("Would you like to play the guessing game again? Yes or No: ").strip().lower()
#   if play_again_quest == "yes":
#     guess_num()
#   else:
#     print("Thank you for playing the Guess number game! ")

# guess_num()
# # In my next lesson: Check final code by Angela and upload this to github


# # The randint function includes both extremes. random.randint(a, b) 