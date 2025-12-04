# Rock Paper Scissors - Machine Learning Project

Download the executable to play here - https://github.com/nathanaelmbale/rock_paper_scissors_machine_learning/blob/human/dist/RockPaperScissors.exe

A machine learning-powered Rock Paper Scissors game with an AI player that learns opponent patterns to predict and counter moves.

## Project Overview

This project is divided into two main branches, each serving a different purpose:

### 📊 **main** Branch - AI vs AI
The `main` branch contains bot-vs-bot gameplay where different AI players compete against each other:
- **Mrugesh Bot**: Strategy-based AI player
- **Abbey Bot**: Pattern recognition bot
- **Quincy Bot**: Another AI opponent
- **Kris Bot**: Additional AI competitor

Use this branch to test and train your AI model against other algorithms.

### 🎮 **human** Branch - Human vs AI
The `human` branch is where you can play interactively against the AI:
- Features a best-of-10 game against your trained AI model
- The AI learns from your moves and predicts your next play
- Shows real-time score tracking and win rates
- Includes console feedback with emoji indicators

**You are currently on the `human` branch**, which contains the interactive game mode.

## 📦 Running the Executable

### Getting the Executable

The executable file is located in:
```
dist/RockPaperScissors.exe
```

### Running the Game

Simply double-click `RockPaperScissors.exe` to launch the game. No Python installation required!

- The executable is self-contained and includes all dependencies
- Play best-of-10 rounds against the AI
- Type 'Rock', 'Paper', or 'Scissors' (or 'R', 'P', 'S' for short)

### Generating a New Executable

If you modify the code and want to rebuild the executable:

1. Install PyInstaller:
   ```powershell
   pip install pyinstaller
   ```

2. Generate the executable:
   ```powershell
   pyinstaller --onefile --console --name="RockPaperScissors" main.py
   ```

3. Find the new executable in the `dist/` folder

## 🏗️ Project Structure

```
├── main.py                 # Entry point for interactive game (human vs AI)
├── RPS.py                  # AI player model and training logic
├── RPS_game.py            # Game logic and bot implementations
├── test_module.py         # Unit tests
├── dist/
│   └── RockPaperScissors.exe   # Compiled executable
├── README.md              # This file
```

## 🤖 How the AI Works

The AI player (in `RPS.py`) learns from game history:
- Tracks opponent move patterns
- Predicts the next likely move
- Counters with the winning play

## 🎯 How to Play

When you run the game:
1. You'll be prompted to enter your move for each round
2. The AI makes its prediction and counters your play
3. Results are displayed with emojis:
   - 🎉 = You win
   - 🤖 = AI wins
   - 🤝 = Tie

Play 10 rounds total, and your win rate will be calculated at the end.

## 📚 References

- Original project instructions: https://www.freecodecamp.org/learn/machine-learning-with-python/machine-learning-with-python-projects/rock-paper-scissors

