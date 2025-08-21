#!/usr/bin/env python3
"""
Chess Game - Main Entry Point

A complete chess game implementation with GUI using tkinter.
Features:
- Full chess rules implementation
- Graphical user interface
- Move validation
- Check/checkmate detection
- Pawn promotion
- Legal move highlighting
- Game state tracking

To run the game:
    python main.py

Controls:
- Click on a piece to select it
- Click on a destination square to move
- The game will highlight possible moves for selected pieces
- Use the "New Game" button to restart
- Use the "Quit" button to exit

Author: AI Assistant
"""

import sys
import tkinter as tk
from tkinter import messagebox
from chess_gui import ChessGUI

def start_human_vs_human():
    """Start human vs human game."""
    print("Starting Human vs Human game...")
    root.destroy()
    game = ChessGUI(ai_mode=False)
    game.run()

def start_human_vs_ai_easy():
    """Start human vs AI game (Easy)."""
    print("Starting Human vs AI game (Easy)...")
    root.destroy()
    game = ChessGUI(ai_mode=True, ai_difficulty='easy')
    game.run()

def start_human_vs_ai_medium():
    """Start human vs AI game (Medium)."""
    print("Starting Human vs AI game (Medium)...")
    root.destroy()
    game = ChessGUI(ai_mode=True, ai_difficulty='medium')
    game.run()

def start_human_vs_ai_hard():
    """Start human vs AI game (Hard)."""
    print("Starting Human vs AI game (Hard)...")
    root.destroy()
    game = ChessGUI(ai_mode=True, ai_difficulty='hard')
    game.run()

def main():
    """Main function to start the chess game launcher."""
    global root
    try:
        # Create and run the chess game launcher
        print("Starting Chess Game Launcher...")
        print("="*50)
        print("Welcome to Chess v2.0 with AI Support!")
        print("Features:")
        print("- Human vs Human mode")
        print("- Human vs AI mode with multiple difficulty levels")
        print("- Full chess rules implementation")
        print("- Beautiful graphical interface")
        print("- Legal move highlighting")
        print("- Check/checkmate detection")
        print("="*50)
        
        # Create simple launcher window
        root = tk.Tk()
        root.title("Chess Game Launcher")
        root.geometry("380x400")
        
        # Create UI elements
        tk.Label(root, text="♔ Chess Game v2.0 ♛", font=("Arial", 18, "bold")).pack(pady=15)
        tk.Label(root, text="Choose Game Mode:", font=("Arial", 12)).pack(pady=10)
        
        # Human vs Human
        tk.Button(root, text="Human vs Human", command=start_human_vs_human, 
                 font=("Arial", 11), width=25, height=2, bg="#3498db", fg="white").pack(pady=3)
        
        # AI Opponents
        tk.Label(root, text="Human vs AI:", font=("Arial", 11, "bold")).pack(pady=(15, 5))
        
        tk.Button(root, text="Easy (Beginner Bot)", command=start_human_vs_ai_easy,
                 font=("Arial", 10), width=25, height=1, bg="#2ecc71", fg="white").pack(pady=2)
        
        tk.Button(root, text="Medium (Intermediate Bot)", command=start_human_vs_ai_medium,
                 font=("Arial", 10), width=25, height=1, bg="#f39c12", fg="white").pack(pady=2)
        
        tk.Button(root, text="Hard (Expert Bot)", command=start_human_vs_ai_hard,
                 font=("Arial", 10), width=25, height=1, bg="#e74c3c", fg="white").pack(pady=2)
        
        # Quit button
        tk.Button(root, text="Quit", command=root.quit,
                 font=("Arial", 11), width=25, height=1, bg="#95a5a6", fg="white").pack(pady=20)
        
        root.mainloop()
        
    except KeyboardInterrupt:
        print("\nLauncher interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}")
        messagebox.showerror("Error", f"An error occurred: {e}")
        sys.exit(1)
    
    print("Thanks for playing Chess!")

if __name__ == "__main__":
    main()
