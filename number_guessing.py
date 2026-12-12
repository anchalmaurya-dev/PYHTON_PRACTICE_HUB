def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try a bigger number.")

        elif guess > secret_number:
            print("Too high! Try a smaller number.")

        else:
            print("Congratulations! You guessed it.")
            print("Total attempts:", attempts)
            break


if __name__ == "__main__":
    number_guessing_game()