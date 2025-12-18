# Minesweeper (Python)

This project is a basic implementation of the classic Minesweeper game, written entirely in Python.  
It includes both an interactive command-line version of the game and a simple automated bot that can solve certain boards.

---

## How the Game Works

Minesweeper is played on a rectangular grid of cells.

- Some cells contain mines.
- The goal is to reveal all cells that do NOT contain a mine.
- At the start, all cells are hidden.
- Revealing a safe cell shows a number indicating how many adjacent cells contain mines.
- Adjacent cells include vertical, horizontal, and diagonal neighbors.
- Players can flag cells they believe contain mines.
- Revealing a mine ends the game.
- Revealing all non-mine cells wins the game.

---

## Board Representation

The game uses two 2D lists:

### Game Board
This is the board shown to the user.

- '?' represents a hidden cell
- '\u2691' represents a flagged cell
- A digit character ('0'–'8') represents a revealed cell

### Helper Board
This board is hidden from the player and stores the true game state.

- -1 represents a mine
- Non-negative integers represent the number of adjacent mines

---

## Features

- Dynamic board size chosen by the user
- Three difficulty levels:
  - EASY (10% mines)
  - MEDIUM (30% mines)
  - HARD (50% mines)
- Text-based user interaction
- Proper win and loss detection
- Automatic flagging of remaining mines upon victory
- Naive bot capable of solving specific solvable boards

---

## Bot Functionality

The bot simulates left-clicking and right-clicking on the game board using logical rules:

- If all mines around a revealed cell are already flagged, remaining neighbors are safe to reveal
- If all safe neighbors are revealed, remaining hidden neighbors must be mines and are flagged

The bot does not guess and will only work on boards designed to be solvable using these rules.

---


## Learning Objectives

This project demonstrates:

- Working with nested lists
- Writing helper functions
- Using loops and conditionals effectively
- Handling user input
- Raising exceptions
- Designing simple game logic
- Passing functions as arguments

---

## Notes

- Random mine placement uses `random.seed` during testing for reproducibility
- The bot does not access the helper board directly
