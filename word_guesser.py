# Word Guessing Game
# This game allows players to guess the Gen-Z word within a certain number of attempts. If they guess the word, they win. If they run out of attempts, they lose. 

# ~~~~~~~~~~~~~~~ GenZ Word Guessing Game ~~~~~~~~~~~~~~~

import random

word_bank = ['rizz', 'tiktok', 'skibidi', 'sheesh', 'lowkey', 'gatekeeping', 'ghosting', 'snatched', 'cooked']

word = random.choice(word_bank)

guessedWord = ['_'] * len(word)
attempts = 10


print('Welcome to the GenZ Word Guessing Game!')

while attempts > 0:
    print('\nCurrent word: ' + ' '.join(guessedWord))

    guess = input('Guess a letter: ').lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
                print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! Attempts left: ' + str(attempts))

    if '_' not in guessedWord:
        print('\nCongratulations!! You guessed the word: ' + word)
        break

if attempts == 0 and '_' in guessedWord:
  print('\nYou\'ve run out of attempts! The word was: ' + word)