import random

def play():
   low, high = 1, 250
   max_attempts = 7
   secret = random.randint(low, high)

   print(f"\nI am thinking of a number between {low} and {high}.")
   print(f"You habe {max_attempts} attempts. All the best!!\n")

   for attempt in range(1, max_attempts + 1):          
      while True:
       try:
       
        guess = int(input(f"Attempt {attempt}/{max_attempts} - your guess: "))
        break
       except ValueError:
        print("Please enter a whole number.")

      if guess < secret:
       print("Too low!\n")
      elif guess > secret:
       print("Too high!\n")
      else:
       print(f"Correct! you got it in {attempt} attempts.")
       return

 
   print(f"Out of attempts. The number was {secret}.")

def main():
  while True:
    play()
    again = input("\nPlay again? (y/n): ").strip.lower()
    if again != "y":
      print("Thanks for playing")
      break

if __name__ == "__main__":
    main()

