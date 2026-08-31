🎮 Hangman Game

A simple text-based Hangman Game developed using Python. The player has to guess a randomly selected hidden word by entering one letter at a time.

The game provides a maximum of 6 incorrect guesses. The player wins by guessing all the letters before running out of attempts.

---

📌 Project Overview

This project is a beginner-friendly Python console application created to demonstrate fundamental programming concepts such as:

- Lists
- Strings
- Functions
- "while" loops
- "if-else" statements
- Random word selection
- User input
- Input validation

The game does not require any external files, APIs, graphics, or audio.

---

🎯 Objective

The main objective of this project is to create an interactive word-guessing game where:

1. A word is randomly selected from a predefined list.
2. The player guesses the word one letter at a time.
3. Correct guesses reveal the corresponding letters.
4. Incorrect guesses reduce the remaining attempts.
5. The game ends when the player either guesses the complete word or reaches 6 incorrect guesses.

---

✨ Features

- 🎲 Randomly selects a word
- 📝 Contains 15 predefined words
- 🔤 Allows one-letter guesses
- ❌ Maximum 6 incorrect attempts
- 🔄 Prevents duplicate guesses
- ✅ Validates user input
- 🏆 Displays a winning message
- 💀 Displays a game-over message
- 💻 Runs completely in the console
- 🚫 No external files or APIs required

---

📚 Predefined Words

The game contains the following 15 words:

python
computer
program
keyboard
developer
internet
software
hardware
variable
function
database
algorithm
compiler
debugging
network

One word is selected randomly every time the game starts.

---

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Random Module| Randomly selects the secret word
Console| User input and game output

---

⚙️ How the Game Works

Step 1: Select a Random Word

The "random.choice()" function selects one word from the predefined list.

secret_word = random.choice(WORDS)

Step 2: Store Guessed Letters

An empty list is created to store the letters entered by the player.

guessed_letters = []

Step 3: Track Incorrect Attempts

The number of incorrect guesses starts from zero.

wrong_attempts = 0

Step 4: Display the Hidden Word

Un guessed letters are displayed as underscores.

For example:

p _ _ _ o _

Step 5: Take User Input

The player enters one alphabet letter.

The program checks whether the input is valid before continuing.

Step 6: Check the Guess

If the letter exists in the secret word, it is revealed.

If it does not exist, the number of incorrect attempts increases.

Step 7: Check Winning Condition

The program checks whether all letters of the secret word have been guessed.

If yes, the player wins.

Step 8: Check Losing Condition

If the player makes 6 incorrect guesses, the game ends and the correct word is displayed.

---

🧠 Python Concepts Used

1. Lists

Lists are used to store the predefined words and the letters guessed by the player.

WORDS = ["python", "computer", "program"]

2. Strings

Strings are used to store and process the secret word and user input.

3. Random Module

The "random" module is used to select a word randomly.

random.choice(WORDS)

4. While Loop

The "while" loop keeps the game running until the player wins or loses.

5. If-Else Statements

Conditional statements are used to check guesses, validate input, and determine the game result.

6. Functions

Functions divide the program into smaller and more manageable sections.

---

▶️ How to Run the Project

Requirements

- Python 3.x
- Any Python-supported code editor or IDE

Run the Program

Open the project folder in your terminal and run:

python hangman.py

If your system uses "python3", run:

python3 hangman.py

---

🎮 Sample Gameplay

==================================================
            WELCOME TO HANGMAN GAME
==================================================
You have 6 incorrect guesses.
Guess the hidden word one letter at a time.

Word : _ _ _ _ _ _ _
Guessed Letters : None
Remaining Attempts : 6

Enter a letter: p
Correct guess!

Word : p _ _ _ _ _ _
Guessed Letters : p
Remaining Attempts : 6

Enter a letter: x
Incorrect guess!

Word : p _ _ _ _ _ _
Guessed Letters : p x
Remaining Attempts : 5

The game continues until the player guesses the word or uses all six incorrect attempts.

---

📂 Project Structure

Hangman-Game/
│
├── hangman.py
└── README.md

- "hangman.py" → Contains the complete Python game.
- "README.md" → Contains project documentation and instructions.

---

🚀 Future Improvements

The project can be extended in the future by adding:

- Different difficulty levels
- More predefined words
- Categories such as Technology, Animals, Sports, etc.
- Score tracking
- Multiple rounds
- Hints
- A graphical user interface
- Hangman ASCII graphics
- A larger word database

---

👨‍💻 Project Purpose

This project was developed as a Python internship project to demonstrate understanding of basic programming concepts, logical thinking, user interaction, and problem-solving using Python.

---

📄 License

This project is created for educational and internship purposes.