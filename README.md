# Rock-Paper-Scissors

![Rock-Paper-Scissors Game](https://img.shields.io/badge/Python-3.x-blue.svg)  
A simple, interactive console-based Rock-Paper-Scissors game built in Python. Challenge the computer in this classic game of strategy and luck!

## Description

This project implements a basic Rock-Paper-Scissors game where:

- The user selects "rock", "paper", or "scissor" via console input.
- The computer randomly chooses its move.
- The winner is determined based on standard rules:
  - Rock beats Scissors
  - Scissors beats Paper
  - Paper beats Rock
- The game supports multiple rounds, allowing the user to continue playing until they choose to stop.

It's a great beginner-friendly example of using user input, random selection, and conditional logic in Python.

## Features

- **Interactive Gameplay**: Play directly in the terminal with real-time feedback.
- **Input Validation**: Ensures the user enters a valid choice ("rock", "paper", or "scissor").
- **Multi-Round Support**: Keep playing as long as you want with a simple yes/no prompt.
- **Clear Outcomes**: Displays "DRAW!", "User Won!", or "Computer(PC) Won!" after each round.

## Requirements

- Python 3.x (tested on Python 3.12)
- No external libraries required beyond the standard library (uses `random` for AI choices).

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/alahyarlou/rock-paper-scissors.git
   ```
2. Navigate to the project directory:
   ```
   cd rock-paper-scissors
   ```

Alternatively, download the `rock_paper_scissors.py` file directly and run it.

## Usage

Run the script from the command line:

```
python rock_paper_scissors.py
```

### Example Gameplay

```
pick your choice:(rock,paper,scissor) rock
== User Won! ==
Do you want to continue?(y/n) y
pick your choice:(rock,paper,scissor) paper
== DRAW! ==
Do you want to continue?(y/n) n
```

- Enter your choice when prompted.
- The game will announce the winner or draw.
- Type "y" to play another round or "n" to exit.

## Code Structure

- **`get_user_input()`**: Handles user input with validation loop.
- **`get_pc_input()`**: Generates the computer's random choice.
- **`determine_winner(user_input, pc_input)`**: Compares choices and prints the result.
- Main loop: Runs the game repeatedly until the user quits.

## Contributing

Contributions are welcome! Feel free to submit pull requests for improvements, such as adding score tracking, GUI support, or multiplayer features.

1. Fork the repository.
2. Create a new branch (`git checkout -b feature-branch`).
3. Commit your changes (`git commit -m 'Add new feature'`).
4. Push to the branch (`git push origin feature-branch`).
5. Open a pull request.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by classic console games.
- Built as a fun Python exercise for beginners.

If you have questions or suggestions, open an issue or reach out! Happy gaming! 🎮
