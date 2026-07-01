def guess_game():
    import random
    number= random.randint(1, 100)
    guess= 0
    attempts= 0 
    while guess != number:
        guess = int(input("guess a number between 1 and 100:"))
        attempts += 1
        if guess < number:
            print("too low!")
        elif guess > number:
            print("too high!")
        else:
            print("it's right!!")
    print(f"number of attempts: {attempts}")
guess_game()