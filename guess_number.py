import random

# Generate the secret number
secret_number = random.randint(1, 50)
attempts = 0

print("I'm thinking of a number between 1 and 50. Can you guess it?")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == secret_number:
        print(f"🎉 Congratulations! You guessed the number {secret_number} in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("⬆️ Too low! Try again.")
    else:
        print("⬇️ Too high! Try again.")
