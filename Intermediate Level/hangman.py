import random

hangman_stages = {0:(""" 
                         +---+
                             |
                             |
                             |
                             |
                  ______________"""),
                  1:(""" 
                         +---+
                         O   |
                             |
                             |
                             |
                  ______________"""),
                  2:(""" 
                         +---+
                         O   |
                         |   |
                             |
                             |
                  ______________"""),
                  3:(""" 
                         +---+
                         O   |
                        /|   |
                             |
                             |
                  ______________"""),
                  4:(""" 
                         +---+
                         O   |
                        /|\\  |
                             |
                             |
                  ______________"""),
                  5:(""" 
                         +---+
                         O   |
                        /|\\  |
                        /   |
                            |
                  ______________"""),
                  6:(""" 
                         +---+
                         O   |
                        /|\\  |
                        / \\  |
                             |
                  ______________""")}

word_list = {
    "telescope": "I let you see the stars up close without leaving Earth.",
    "echo": "I speak without a mouth and hear without ears. I have no body, but I come alive with sound.",
    "library": "I have many spines but no bones, and many leaves but no branches.",
    "compass": "I always know which way is North, no matter where you take me.",
    "volcano": "I am a mountain that can blow its top when I get too hot.",
    "submarine": "I am a ship that sinks on purpose to travel.",
    "piano": "I have 88 keys but cannot open a single door.",
    "shadow": "I can only live where there is light, but I die if the light shines right on me.",
    "anchor": "To use me you must throw me away, but to keep me you must pull me in.",
    "clock": "I have hands but cannot hold anything, and a face but no smile."
}

def display_hangman(wrong_guesses):
    print("Your Hangman🙆:")
    print(hangman_stages[wrong_guesses])
    print(f"Wrong Guesses Left = {6-wrong_guesses}")

def display_hints(hint, guessed_letters, word):
    display_word = [letter if letter in guessed_letters else "_" for letter in word]
    print(f"{display_word}")
    print(f"Hint: {hint}")


def play_hangman():
    word = random.choice(list(word_list.keys()))
    hint = word_list[word]
    word_letters = set(word)
    guessed_letters = set()
    wrong_guesses = 0

    print("====================")
    print(" Welcome to Hangman ")
    print("====================")
    while True:
        display_hangman(wrong_guesses)
        display_hints(hint, guessed_letters, word)
        if word_letters.issubset(guessed_letters):
            print(f"You word was {word}")
            print("*************************")
            print("Congratulations!! YOU WON")
            print("*************************")
            return

        if wrong_guesses == 6:
            print(f"You word was {word}")
            print("****************")
            print("Sorry!! YOU LOST")
            print("****************")
            return
        guess_letter = input("Guess a letter: ")
        if guess_letter in guessed_letters:
            print(f"You already guessed leteer \"{guess_letter}\"")
            continue
        guessed_letters.add(guess_letter)
        if guess_letter in word:
            print(f"YAY! letter \"{guess_letter}\" is present in you word")
            
        else:
            print(f"letter \"{guess_letter}\" is not in word")
            wrong_guesses += 1

        

if __name__ == "__main__":
    play_hangman()


