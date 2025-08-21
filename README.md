# Chess Game v2.0 with AI Support

A complete chess implementation in Python with GUI, console interfaces, and intelligent AI opponent.

## Features

- **Full Chess Rules**: All standard chess rules implemented including:
  - Piece movement validation
  - Check and checkmate detection
  - Stalemate detection
  - Pawn promotion
  - Move validation preventing self-check
  - En passant support (partially implemented)
  - Castling support (basic implementation)

- **Multiple Game Modes**:
  - **Human vs Human**: Classic two-player mode
  - **Human vs AI**: Play against intelligent computer opponent
  - **GUI Mode**: Beautiful graphical interface using tkinter
  - **Console Mode**: Text-based interface for terminal play

- **AI Features**:
  - **Three Difficulty Levels**:
    - Easy (Beginner Bot): Makes occasional mistakes, good for learning
    - Medium (Intermediate Bot): Balanced gameplay with tactical awareness  
    - Hard (Expert Bot): Strong tactical play, challenging opponent
  - **Minimax Algorithm**: Advanced move calculation with alpha-beta pruning
  - **Position Evaluation**: Considers piece values, positioning, and strategy
  - **Threaded Processing**: AI thinking doesn't freeze the interface

- **Game Features**:
  - Legal move highlighting
  - Turn-based gameplay
  - Game state tracking
  - Move history
  - Reset/New game functionality
  - Interactive game launcher

## Files

- `main.py` - Main entry point with game launcher
- `chess_launcher.py` - Interactive game mode selection launcher  
- `chess_console.py` - Console version entry point
- `chess_game.py` - Core game logic and rules
- `chess_pieces.py` - Chess piece classes and movement logic
- `chess_gui.py` - GUI interface using tkinter
- `chess_ai.py` - AI engine with minimax algorithm
- `test_chess.py` - Test suite for game functionality
- `README.md` - This file

## How to Run

### GUI Version (Recommended)
```bash
python main.py
```

### Console Version
```bash
python chess_console.py
```

## How to Play

### GUI Version
1. Click on a piece to select it
2. Valid moves will be highlighted in green
3. Click on a destination square to move
4. Use "New Game" button to restart
5. Use "Quit" button to exit

### Console Version
1. Enter moves in chess notation (e.g., "e2 e4")
2. Type "help" for detailed instructions
3. Type "quit" to exit the game

## Chess Notation

The game uses standard algebraic notation:
- **Files (columns)**: a-h (left to right)
- **Ranks (rows)**: 1-8 (bottom to top for white)
- **Example moves**: 
  - "e2 e4" - Move pawn from e2 to e4
  - "g1 f3" - Move knight from g1 to f3

## Game Rules Implemented

### Piece Movement
- ♟/♙ **Pawn**: Moves forward one square, captures diagonally, initial two-square move
- ♜/♖ **Rook**: Moves horizontally and vertically
- ♞/♘ **Knight**: Moves in L-shape (2+1 squares)
- ♝/♗ **Bishop**: Moves diagonally
- ♛/♕ **Queen**: Combines rook and bishop movement
- ♚/♔ **King**: Moves one square in any direction

### Special Rules
- **Check**: When king is under attack
- **Checkmate**: When king is under attack with no legal moves
- **Stalemate**: When no legal moves available but not in check
- **Pawn Promotion**: Pawns reaching the end rank promote to other pieces
- **Move Validation**: Prevents moves that would put own king in check

## Requirements

- Python 3.6 or higher
- tkinter (usually included with Python)

## Game Controls

### GUI Mode
- **Left Click**: Select piece or destination
- **New Game Button**: Reset the game
- **Quit Button**: Exit the application

### Console Mode
- **Move Input**: Type moves like "e2 e4"
- **help**: Show help information
- **quit**: Exit the game

## Color Scheme

The GUI uses a classic chess board color scheme:
- **Light squares**: Cream (#F0D9B5)
- **Dark squares**: Brown (#B58863)
- **Selected piece**: Gold (#FFD700)
- **Possible moves**: Light green (#90EE90)

## Unicode Chess Symbols

The game displays pieces using Unicode symbols:
- White: ♔ ♕ ♖ ♗ ♘ ♙
- Black: ♚ ♛ ♜ ♝ ♞ ♟

## AI Technical Details

### Minimax Algorithm
- **Search Depth**: 2-4 moves ahead depending on difficulty
- **Alpha-Beta Pruning**: Optimizes search performance
- **Position Evaluation**: Considers material value, piece positioning, king safety
- **Difficulty Scaling**: Easy mode adds randomness, Hard mode uses deeper search

### Evaluation Function
- **Material Values**: Pawn=100, Knight=320, Bishop=330, Rook=500, Queen=900
- **Positional Bonuses**: Rewards good piece placement
- **Center Control**: Bonus for controlling center squares
- **King Safety**: Penalties for exposed king

## Future Enhancements

Potential improvements that could be added:
- Complete en passant implementation
- Full castling validation (check for attacks on path)
- Opening book for AI
- Endgame tablebase lookup
- Move timer/clock
- Game save/load functionality
- Move notation display and PGN export
- Threefold repetition rule
- 50-move rule
- Online multiplayer
- Tournament mode

## License

This chess game is created as a demonstration project. Feel free to modify and distribute.

## Troubleshooting

**If you encounter issues:**

1. **Import errors**: Make sure all Python files are in the same directory
2. **GUI not appearing**: Ensure tkinter is installed (`python -m tkinter` to test)
3. **Unicode symbols not displaying**: Your terminal/system might not support chess Unicode characters

**Common Error Solutions:**
- Python not found: Make sure Python 3.6+ is installed
- Permission errors: Run from a directory you have write access to
- Module not found: Ensure all game files are in the same folder

## Author

Created by AI Assistant as a complete chess implementation in Python.

Enjoy playing chess! 🏁
