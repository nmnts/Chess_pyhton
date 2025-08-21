"""
Chess Game Launcher

Provides a menu to choose between different game modes:
- Human vs Human
- Human vs AI (with difficulty selection)
"""

import tkinter as tk
from tkinter import ttk, messagebox
from chess_gui import ChessGUI
from chess_ai import ChessAIManager
import sys

class ChessLauncher:
    """Chess game launcher with mode selection."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Chess Game Launcher")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.selected_mode = tk.StringVar(value="human")
        self.selected_difficulty = tk.StringVar(value="medium")
        
        self.create_widgets()
        
        # Center the window after all widgets are created
        self.center_window()
    
    def create_widgets(self):
        """Create the launcher interface."""
        # Main frame
        main_frame = tk.Frame(self.root, padx=40, pady=30)
        main_frame.pack(fill='both', expand=True)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="♔ Chess Game ♛",
            font=("Arial", 24, "bold"),
            fg="#2C3E50"
        )
        title_label.pack(pady=(0, 30))
        
        # Game mode selection
        mode_frame = tk.LabelFrame(main_frame, text="Game Mode", font=("Arial", 14, "bold"))
        mode_frame.pack(fill='x', pady=(0, 20))
        
        # Human vs Human option
        human_radio = tk.Radiobutton(
            mode_frame,
            text="Human vs Human",
            variable=self.selected_mode,
            value="human",
            font=("Arial", 12),
            command=self.on_mode_change
        )
        human_radio.pack(anchor='w', padx=20, pady=(10, 5))
        
        human_desc = tk.Label(
            mode_frame,
            text="Play against another human player",
            font=("Arial", 10),
            fg="gray"
        )
        human_desc.pack(anchor='w', padx=40, pady=(0, 10))
        
        # Human vs AI option
        ai_radio = tk.Radiobutton(
            mode_frame,
            text="Human vs AI",
            variable=self.selected_mode,
            value="ai",
            font=("Arial", 12),
            command=self.on_mode_change
        )
        ai_radio.pack(anchor='w', padx=20, pady=5)
        
        ai_desc = tk.Label(
            mode_frame,
            text="Play against the computer",
            font=("Arial", 10),
            fg="gray"
        )
        ai_desc.pack(anchor='w', padx=40, pady=(0, 10))
        
        # AI Difficulty selection
        self.difficulty_frame = tk.LabelFrame(
            main_frame, 
            text="AI Difficulty", 
            font=("Arial", 14, "bold")
        )
        self.difficulty_frame.pack(fill='x', pady=(0, 20))
        
        # Get difficulty information
        difficulties = ChessAIManager.get_difficulty_info()
        
        for difficulty, info in difficulties.items():
            difficulty_radio = tk.Radiobutton(
                self.difficulty_frame,
                text=f"{info['name']}",
                variable=self.selected_difficulty,
                value=difficulty,
                font=("Arial", 12)
            )
            difficulty_radio.pack(anchor='w', padx=20, pady=5)
            
            difficulty_desc = tk.Label(
                self.difficulty_frame,
                text=info['description'],
                font=("Arial", 10),
                fg="gray"
            )
            difficulty_desc.pack(anchor='w', padx=40, pady=(0, 5))
        
        # Initially disable difficulty selection
        self.toggle_difficulty_frame(False)
        
        # Control buttons
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill='x', pady=(20, 0))
        
        start_button = tk.Button(
            button_frame,
            text="Start Game",
            command=self.start_game,
            font=("Arial", 14, "bold"),
            bg="#27AE60",
            fg="white",
            padx=30,
            pady=10
        )
        start_button.pack(side='left', padx=(0, 10))
        
        quit_button = tk.Button(
            button_frame,
            text="Quit",
            command=self.root.quit,
            font=("Arial", 14),
            bg="#E74C3C",
            fg="white",
            padx=30,
            pady=10
        )
        quit_button.pack(side='right')
        
        # Instructions
        instructions = tk.Label(
            main_frame,
            text="Choose your game mode and difficulty, then click 'Start Game' to begin!",
            font=("Arial", 11),
            fg="#7F8C8D",
            wraplength=400
        )
        instructions.pack(pady=(20, 0))
        
        # Version info
        version_label = tk.Label(
            main_frame,
            text="Chess v2.0 with AI Support",
            font=("Arial", 9),
            fg="#95A5A6"
        )
        version_label.pack(side='bottom', pady=(20, 0))
    
    def on_mode_change(self):
        """Handle game mode selection change."""
        is_ai_mode = self.selected_mode.get() == "ai"
        self.toggle_difficulty_frame(is_ai_mode)
    
    def center_window(self):
        """Center the window on the screen."""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def toggle_difficulty_frame(self, enabled):
        """Enable or disable the difficulty selection frame."""
        state = "normal" if enabled else "disabled"
        
        for child in self.difficulty_frame.winfo_children():
            if isinstance(child, (tk.Radiobutton, tk.Label)):
                child.config(state=state)
        
        # Change frame appearance
        if enabled:
            self.difficulty_frame.config(fg="black")
        else:
            self.difficulty_frame.config(fg="gray")
    
    def start_game(self):
        """Start the selected game mode."""
        try:
            mode = self.selected_mode.get()
            print(f"Starting game with mode: {mode}")
            
            if mode == "human":
                print("Starting Human vs Human game...")
                # Start human vs human game
                self.root.destroy()
                game = ChessGUI(ai_mode=False)
                game.run()
            elif mode == "ai":
                difficulty = self.selected_difficulty.get()
                print(f"Starting Human vs AI game with difficulty: {difficulty}")
                # Start human vs AI game
                self.root.destroy()
                game = ChessGUI(ai_mode=True, ai_difficulty=difficulty)
                game.run()
            else:
                print(f"Invalid mode selected: {mode}")
                messagebox.showerror("Error", "Please select a game mode!")
                
        except Exception as e:
            print(f"Error starting game: {e}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("Error", f"Failed to start game: {e}")
    
    def run(self):
        """Start the launcher."""
        try:
            self.root.mainloop()
        except KeyboardInterrupt:
            print("Launcher interrupted.")

def main():
    """Main function for the chess launcher."""
    try:
        print("Starting Chess Game Launcher...")
        launcher = ChessLauncher()
        launcher.run()
    except Exception as e:
        print(f"Error starting launcher: {e}")
        messagebox.showerror("Error", f"Failed to start launcher: {e}")

if __name__ == "__main__":
    main()
