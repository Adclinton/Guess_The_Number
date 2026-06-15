# Plan: 
"""
1.The computer should choose a number
1 Ask the user to choose difficulty level (Function)
2. The user should Guess a number
3. Compare the user's number to the chosen number by computer. (Function)
4. repeat the process. 
5. 
"""
from Title import title_ascii
from random import randint


def guess_num():
  display = title_ascii
  print(display)
  hard_level_turn = 5
  easy_level_turn = 10

  print("Welcome to the Number Guessing Game!")
  print("I am thinking of a number between 1 and 100")

  num_to_guess = randint(1,100) 
  user_diff_level = input("Enter the Level of Difficulty you want to Play at: Type 'easy' or 'Hard': ").strip().lower()

  def difficulty_level(user_diff_level):
    if user_diff_level == 'hard':
      return hard_level_turn
    elif user_diff_level == 'easy':
      return easy_level_turn
  turns = difficulty_level(user_diff_level)

  print(f"You have {turns} remaining to guess the number")
  user_guess = int(input("Guess a number: "))

  def compare(user_guess, num_to_guess, turns):
    run_out = False
    while not run_out:
      if turns == 1 and user_guess != num_to_guess:
        print(f"You've run out of guesses, You loose! The actual number to guess was {num_to_guess}")
        run_out = True
        return
      else:
          if user_guess < num_to_guess:
            print("Too Low! ")
            turns -= 1
            print(f"You have {turns} remaining to guess the number")
          elif user_guess > num_to_guess:
            print("Too High! ")
            turns -= 1
            print(f"You have {turns} remaining guesses to guess the number")
          else:
            print(f"You got it 🎉🎉. {user_guess} is indeed the number to guess!")
            return 
      user_guess = int(input("Guess Again: "))  
  compare(user_guess, num_to_guess, turns)


  play_again_quest = input("Would you like to play the guessing game again? Yes or No: ").strip().lower()
  if play_again_quest == "yes":
    guess_num()
  else:
    print("Thank you for playing the Guess number game! ")

output = guess_num()


