
# 📘 Assignment: Games in Python

## 🎯 Objective

Build a Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Hangman Game

#### Description
Create a program that prepares a randomly selected word and tracks the player's guesses and remaining attempts.

#### Requirements
Completed program should:

- Define a list containing at least five possible words.
- Randomly select a word from the list.
- Use underscores to represent letters that have not been guessed.
- Set and track a specific number of incorrect guesses remaining.
- Accept one letter guess at a time from the user.

### 🛠️ Implement and Complete the Game

#### Description
Build the game loop that updates the hidden word after each guess and ends when the player wins or runs out of attempts.

#### Requirements
Completed program should:

- Display the current word progress in `_ _ _` format.
- Reveal correctly guessed letters in the correct positions.
- Add a repeated guess to the set of already-guessed letters without reducing attempts again.
- Decrease the remaining guesses when the player guesses a letter that is not in the word.
- Continue until the entire word is revealed or no attempts remain.
- Display a clear win message for a successful guess or a lose message that reveals the word.
