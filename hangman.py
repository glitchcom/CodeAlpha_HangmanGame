"""
Task 1: Hangman Game
CodeAlpha Internship
Author: Pratik Subhashchandra Pal
"""

import random

def hangman_game():
    # Predefined words
    words = ["python", "programming", "internship", "codealpha", "developer"]
    
    word = random.choice(words).lower()
    guessed_letters = []
    attempts = 6
    word_display = ["_"] * len(word)
    
    print("\n🎯 Welcome to HANGMAN!")
    print(f"Guess the word: {' '.join(word_display)}")
    print(f"💀 You have {attempts} attempts\n")
    
    while attempts > 0 and "_" in word_display:
        guess = input("Enter a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!\n")
            continue
            
        if guess in guessed_letters:
            print(f"⏳ You already guessed '{guess}'\n")
            continue
            
        guessed_letters.append(guess)
        
        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    word_display[i] = guess
            print(f"✅ Correct! {' '.join(word_display)}")
        else:
            attempts -= 1
            print(f"❌ Wrong! {attempts} attempts left. {' '.join(word_display)}")
        
        print()
    
    if "_" not in word_display:
        print(f"🎉 Congratulations! You guessed it: {word.upper()}")
    else:
        print(f"💀 Game Over! The word was: {word.upper()}")

if __name__ == "__main__":
    hangman_game()"""
Task 1: Hangman Game
CodeAlpha Internship
Author: Pratik Subhashchandra Pal
"""

import random

def hangman_game():
    # Predefined words
    words = ["python", "programming", "internship", "codealpha", "developer"]
    
    word = random.choice(words).lower()
    guessed_letters = []
    attempts = 6
    word_display = ["_"] * len(word)
    
    print("\n🎯 Welcome to HANGMAN!")
    print(f"Guess the word: {' '.join(word_display)}")
    print(f"💀 You have {attempts} attempts\n")
    
    while attempts > 0 and "_" in word_display:
        guess = input("Enter a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single letter!\n")
            continue
            
        if guess in guessed_letters:
            print(f"⏳ You already guessed '{guess}'\n")
            continue
            
        guessed_letters.append(guess)
        
        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    word_display[i] = guess
            print(f"✅ Correct! {' '.join(word_display)}")
        else:
            attempts -= 1
            print(f"❌ Wrong! {attempts} attempts left. {' '.join(word_display)}")
        
        print()
    
    if "_" not in word_display:
        print(f"🎉 Congratulations! You guessed it: {word.upper()}")
    else:
        print(f"💀 Game Over! The word was: {word.upper()}")

if __name__ == "__main__":
    hangman_game()
