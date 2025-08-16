# Multiagent-AI Pacman Project

This repository contains the classic Pacman AI multiagent project, originally developed by UC Berkeley EECS. This project is widely used for teaching concepts in artificial intelligence, search, and multi-agent systems.

## Project Overview

This project simulates the Pacman game environment, where various agents (Pacman and ghosts) interact according to different AI strategies. The core focus is on implementing and experimenting with multi-agent search algorithms, evaluation functions, and adversarial reasoning.

### Key Features

- **Reflex and Search Agents:** Implement and evaluate reflex agents, minimax, alpha-beta pruning, and expectimax agents.
- **Ghost Agents:** Includes random and directional ghost behaviors.
- **Game Environment:** Fully-featured Pacman game with support for keyboard and AI-controlled agents.
- **Graphics and Text Display:** Visualize games using a Tkinter-based graphical UI or run in a text-only mode.
- **Autograder/Testing:** Includes grading utilities and test classes for automatic evaluation of agent performance.

## File Structure

- `multiAgents.py` - Main file to implement your AI agents and evaluation functions.
- `pacman.py` - Core game logic, agent interface, and game management.
- `game.py` - Shared definitions for agents, directions, grid, and game state data.
- `ghostAgents.py` - Predefined ghost agent behaviors.
- `keyboardAgents.py` - Manual agent controls for playing Pacman via keyboard.
- `layout.py` - Handles parsing and storing of maze layouts.
- `graphicsDisplay.py` and `graphicsUtils.py` - Graphical display components.
- `textDisplay.py` - Text-based display for headless environments.
- `util.py` - Utility functions and data structures (queues, counters, etc).
- `grading.py`, `projectParams.py`, `testClasses.py`, `multiagentTestClasses.py`, `testParser.py` - Autograder, testing, and project configuration files.

## Getting Started

### Requirements

- Python 3.x
- Tkinter (for graphical display; included in most standard Python installations)

### Running the Game

To play Pacman manually:

```bash
python pacman.py
```

To run with different agents or layouts:

```bash
python pacman.py -l smallClassic -p ReflexAgent
python pacman.py -l mediumClassic -p MinimaxAgent -a depth=4
```

For a full list of options:

```bash
python pacman.py --help
```

## Attribution

This project is adapted from the UC Berkeley CS188 Pacman AI projects, developed by John DeNero, Dan Klein, and others. See file headers for licensing and attribution details.

Project home: [https://inst.eecs.berkeley.edu/~cs188/sp09/pacman.html](https://inst.eecs.berkeley.edu/~cs188/sp09/pacman.html)

## License

See the source files for detailed licensing information. Use for educational purposes only.
