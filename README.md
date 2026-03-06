# 🎮 Tic Tac Toe using Minimax (Python)

------------------------------------------------------------------------


# 📌 Overview

This project implements a Tic Tac Toe game in Python using the Minimax algorithm, a classic artificial intelligence technique used in decision making and game theory. The algorithm ensures that the AI always chooses the optimal move, making it impossible to defeat when both players play optimally.

The game can run in two modes:

• AI vs AI (default)

• Human vs AI (by uncommenting the provided code snippets)

When both players use the Minimax strategy, the game will always result in a draw, demonstrating optimal gameplay.

This repo has two files, Tic_tac_toe.py is the main file. The file test.py has basic code, which I used for testing. Tic_tac_toe.py is the only main file.

# 🛠 Technologies Used

• Python 3

• Object Oriented Programming

• Minimax Algorithm

• Game Theory Concepts


------------------------------------------------------------------------



# ✨ Features

• Implementation of the Minimax algorithm for optimal gameplay

• AI vs AI gameplay simulation

• Optional Human vs AI mode

• Simple console-based interface

• Board state visualization after every move

• Automatic detection of wins and draws


------------------------------------------------------------------------

# 📸 Preview:

When a human is playing with AI.

<img width="356" height="251" alt="Capture" src="https://github.com/user-attachments/assets/902ec631-49e5-4a6e-87c8-b21941954e89" />

<img width="277" height="223" alt="Capture1" src="https://github.com/user-attachments/assets/a82ab58e-1b61-4fc8-82d7-207d0e68b52e" />

AI playing against itself.

<img width="325" height="301" alt="Capture2" src="https://github.com/user-attachments/assets/595dedca-fb65-4141-ba54-4c368be93158" />


# 🧠 How the Minimax Algorithm Works

The Minimax algorithm recursively evaluates all possible game states and assigns a utility value to each outcome.

• Maximizing player (X) tries to maximize the score

• Minimizing player (O) tries to minimize the score

• The algorithm simulates all possible future moves and selects the best one


📊 Utility Values

Game Result	Utility

X wins	Positive score

O wins	Negative score

Draw	0

The algorithm also considers the number of empty squares so that faster wins and slower losses are prioritized.

# 🟦 Board Representation

The board positions are represented as:

0 | 1 | 2

3 | 4 | 5

6 | 7 | 8


Example board state:

X | O | X

O | X | *

\* | O | *



\* represents an empty square.


------------------------------------------------------------------------



# ▶️ Running Modes

* 🤖 AI vs AI (Default)

The game runs automatically with two AI players.

playGame(TicTacToe(), miniMaxPlayer('X'), miniMaxPlayer('O'))

Since both players use Minimax, the game will always end in a draw.

👤 Human vs AI

* To play against the AI:

Uncomment the code snippets at approximately:

• Line 113

• Line 127

• Line 160

* Don't forget to comment out the AI vs AI line:

playGame(TicTacToe(), miniMaxPlayer('X'), miniMaxPlayer('O'))


Now the user can play against the AI.



------------------------------------------------------------------------



# 📚 Learning Outcomes

This project demonstrates:

• Implementation of game AI using Minimax

• Understanding recursive algorithms

• Exploring state space search

• Designing a program using OOP in Python

------------------------------------------------------------------------


# ⚙️ Installation

Clone the repository:

git clone https://github.com/yourusername/tic-tac-toe-minimax.git

Run the program:

python tic_tac_toe.py


------------------------------------------------------------------------



# 🚀 Future Improvements

Possible enhancements:

• Add GUI using Tkinter or Pygame

• Implement Alpha-Beta pruning to optimize Minimax

• Add difficulty levels

• Build a web version using Flask or JavaScript

------------------------------------------------------------------------



# 📄 License

This project is open-source and intended for learning and academic use.

------------------------------------------------------------------------

# 👤 Author

Ayan Khan

📧 KhanMdAyan0@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/khanmdayan/

💻 GitHub: https://github.com/KhanMdAyan
