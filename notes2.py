import random

print("=== Code Along 2: Guessing Game ===")

secret = random.randint(1, 20)
attempt = 0
guess = 0

while guess != secret:
     attempt += 1

     if attempt > 3:
         print("Sorry you failed to guess the secret number in 3 or less attempts")
         break

     guess = input("Guess a number between 1 and 20: ")

     if guess == secret:
         print("You guess is too low.")
         continue

     if guess > secret:
         print("Your guess is too high.")
         continue

    if guess < secret:
        print(F"You got it in {attempt} attempts.`")


print("Game Over")