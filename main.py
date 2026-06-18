import random

secret_number = random.randint(1, 100)
attempts = 0

print("=== Number Guessing Game ===")
print("I have selected a number between 1 and 100.")

while True:
    try:
        guess = int(input("Enter your guess: "))

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low.")
        elif guess > secret_number:
            print("Too high.")
        else:
            print(f"\nCongratulations!")
            print(f"You guessed the number in {attempts} attempts.")
            break

    except ValueError:
        print("Invalid input. Please enter a number.")