import random

def choses_word():
    words = ['python', 'hangman', 'computer', 'programming', 'developer']
    return random.choice(words)

def display_word(word, guessed_letters):
    return ' '.join(letter if letter in guessed_letters else '_' for letter in word)

def get_guess():
    return input("Enter a letter : ").lower()

def play_game():
    word = choses_word()
    guessed_letters = set()
    wrong_guessed = 0
    max_wrong = 6
    
    print("welcom to hangman")
    
    while wrong_guessed < max_wrong :
        print("\nword : ", display_word(word, guessed_letters))
        guess = get_guess()
        
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct!")
        else:
            print("Wrong!")
            wrong_guessed += 1
            print(f"Wrong guesses: {wrong_guessed}/{max_wrong}")

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word:", word)
            break
    else:
        print("\nGame Over! The word was:", word)


play_game()       
