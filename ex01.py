### Number guessing game

# + Write a function (guessing_game) that takes no arguments.
# + When run, the function chooses a random integer between 0 and 100
#   (inclusive).
# + Then ask the user to guess what number has been chosen.
# + Each time the user enters a guess, the program indicates one of the
# + following:
#   * Too high
#   * Too low
#   * Just right
# + If the user guesses correctly, the program exits. Otherwise, the user is
#   asked to try again.
# + The program only exits after the user guesses correctly.


import random

## AI generated dictionary
words = [
    "apple",
    "bread",
    "chair",
    "cloud",
    "dream",
    "earth",
    "flame",
    "grape",
    "house",
    "light",
    "moon",
    "river",
    "star",
    "tree",
    "wolf"
]


def guessing_game():
    
    """Modifyed variant in accordance with the terms:
    * Modify this program, such that it gives the user only three chances to
    guess the correct number. If they try three times without success, the
    program tells them that they didn’t guess in time and then exits.
    * Not only should you choose a random number, but you should also
    choose a random number base, from 2 to 16, in which the user should
    submit their input. If the user inputs “10” as their guess, you’ll need to
    interpret it in the correct number base; “10” might mean 10 (decimal), or
    2 (binary), or 16 (hexadecimal)."""
    
    answer = random.randint(1, 100)
    base = random.randint(2, 16)
    chances = 3

    print(f'current base: {base}')

    while True:
        chances -= 1
        user_guess = int(input('What is your guess? '), base)

        if user_guess == answer:
            print(f'Right! The answer is {user_guess}')
            break
        
        elif chances == 0:
            print("You did't guess")
            break
        
        elif user_guess < answer:
            print(f'Your guess of {user_guess} is too low!')

        else:
            print(f'Your guess of {user_guess} is too high!')


def guessing_word():
    
    """Try the same thing, but have the program choose a random word from
    the dictionary, and then ask the user to guess the word. (You might want
    to limit yourself to words containing two to five letters, to avoid making
    it too horribly difficult.) Instead of telling the user that they should guess
    a smaller or larger number, have them choose an earlier or later word."""
    
    answer = words[random.randint(1, 15)]
    chances, upper_limit  = 0, 3
    dict_words = dict(zip(words, range(1, 16)))

    print('You should guessing word from this dictionary:')
    print(words)
    print(f'You have only {upper_limit} chances. Good luck!')

    while True:
        chances += 1
        user_guess = input(f'Your {chances} chance: ').lower()

        if not user_guess in words:
            print('Your guess: {user_guess} not in dict. Please try again')
            chances -= 1
            continue

        if user_guess == answer:
            print(f'Right! The answer is {user_guess}')
            break

        elif chances >= upper_limit:
            print("You did't guess")
            break

        elif user_guess < answer:
            print(f'Your guess of {user_guess} is too low!')

        else:
            print(f'Your guess of {user_guess} is too high!')

        


if __name__ == '__main__':
    name = input('Enter your name: ')

    print(f'Hello, {name}')
    while True:
        guessing_word()
        s = 'type \'y\' to continue or anything to break: '

        if input(f'One more time?: {s}') == 'y':
            continue
        else:
            break
