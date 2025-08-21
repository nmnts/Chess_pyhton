"""
Chess GUI using tkinter.
"""

import tkinter as tk
from tkinter import messagebox, simpledialog
from chess_game import ChessGame
from chess_ai import ChessAI, ChessAIManager
import sys
import threading
import time

class ChessGUI:
    """Chess game GUI using tkinter."""
    
    def __init__(self, ai_mode=False, ai_difficulty='medium'):
        self.root = tk.Tk()
        self.root.title("Chess Game")
        self.root.resizable(False, False)
        
        self.game = ChessGame()
        self.selected_square = None
        self.highlighted_moves = []
        
        # AI settings
        self.ai_mode = ai_mode
        self.ai = None
        self.ai_difficulty = ai_difficulty
        self.ai_thinking = False
        
        if self.ai_mode:
            self.ai = ChessAI(color='black', difficulty=ai_difficulty)
            self.root.title(f"Chess Game vs {ChessAIManager.get_difficulty_info()[ai_difficulty]['name']}")
        
        # Colors for the chess board
        self.light_square_color = "#F0D9B5"
        self.dark_square_color = "#B58863"
        self.highlight_color = "#FFFF99"
        self.selected_color = "#FFD700"
        self.possible_move_color = "#90EE90"
        
        self.square_size = 60
        self.board_size = 8 * self.square_size
        
        # Create the UI
        self.create_widgets()
        self.update_board()
        
        # If AI should move first (playing as white), trigger AI move
        if self.ai_mode and self.ai and self.game.current_player == self.ai.color:
            self.root.after(500, self.schedule_ai_move)
        
    def create_widgets(self):
        """Create the GUI widgets."""
        # Main frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(padx=10, pady=10)
        
        # Game info frame
        info_frame = tk.Frame(main_frame)
        info_frame.pack(pady=(0, 10))
        
        self.status_label = tk.Label(
            info_frame, 
            text="White to move", 
            font=("Arial", 14, "bold")
        )
        self.status_label.pack()
        
        # Canvas for the chess board
        self.canvas = tk.Canvas(
            main_frame,
            width=self.board_size,
            height=self.board_size,
            bg="white"
        )
        self.canvas.pack()
        
        # Bind mouse clicks
        self.canvas.bind("<Button-1>", self.on_square_click)
        
        # Button frame
        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=(10, 0))
        
        # Reset button
        reset_button = tk.Button(
            button_frame,
            text="New Game",
            command=self.reset_game,
            font=("Arial", 12)
        )
        reset_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Quit button
        quit_button = tk.Button(
            button_frame,
            text="Quit",
            command=self.root.quit,
            font=("Arial", 12)
        )
        quit_button.pack(side=tk.LEFT)
        
        # Instructions
        instructions = tk.Label(
            main_frame,
            text="Click on a piece to select it, then click on a destination square to move.",
            font=("Arial", 10),
            wraplength=self.board_size
        )
        instructions.pack(pady=(10, 0))
    
    def draw_board(self):
        """Draw the chess board."""
        self.canvas.delete("all")
        
        # Draw squares
        for row in range(8):
            for col in range(8):
                x1 = col * self.square_size
                y1 = row * self.square_size
                x2 = x1 + self.square_size
                y2 = y1 + self.square_size
                
                # Determine square color
                is_light = (row + col) % 2 == 0
                color = self.light_square_color if is_light else self.dark_square_color
                
                # Highlight selected square
                if self.selected_square == (row, col):
                    color = self.selected_color
                elif (row, col) in self.highlighted_moves:
                    color = self.possible_move_color
                
                # Draw square
                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="black",
                    tags=f"square_{row}_{col}"
                )
                
                # Add rank and file labels
                if col == 0:  # Rank labels
                    self.canvas.create_text(
                        x1 + 5, y1 + 5,
                        text=str(8 - row),
                        font=("Arial", 8, "bold"),
                        anchor="nw"
                    )
                if row == 7:  # File labels
                    self.canvas.create_text(
                        x2 - 5, y2 - 5,
                        text=chr(ord('a') + col),
                        font=("Arial", 8, "bold"),
                        anchor="se"
                    )
    
    def draw_pieces(self):
        """Draw the chess pieces on the board."""
        for row in range(8):
            for col in range(8):
                piece = self.game.get_piece_at((row, col))
                if piece:
                    x = col * self.square_size + self.square_size // 2
                    y = row * self.square_size + self.square_size // 2
                    
                    self.canvas.create_text(
                        x, y,
                        text=piece.symbol,
                        font=("Arial", 32),
                        tags=f"piece_{row}_{col}"
                    )
    
    def update_board(self):
        """Update the entire board display."""
        self.draw_board()
        self.draw_pieces()
        self.update_status()
    
    def update_status(self):
        """Update the status label."""
        if self.game.game_over:
            if self.game.winner == 'draw':
                status = "Game Over - Draw!"
            else:
                status = f"Game Over - {self.game.winner.title()} wins!"
        else:
            current_player = self.game.current_player.title()
            if self.ai_thinking:
                status = "AI is thinking..."
            elif self.game.in_check[self.game.current_player]:
                status = f"{current_player} to move (In Check!)"
            else:
                status = f"{current_player} to move"
        
        self.status_label.config(text=status)
    
    def on_square_click(self, event):
        """Handle mouse clicks on the chess board."""
        if self.game.game_over:
            return
        
        # Convert pixel coordinates to board coordinates
        col = event.x // self.square_size
        row = event.y // self.square_size
        
        if not (0 <= row < 8 and 0 <= col < 8):
            return
        
        clicked_pos = (row, col)
        
        if self.selected_square is None:
            # Select a piece
            piece = self.game.get_piece_at(clicked_pos)
            if piece and piece.color == self.game.current_player:
                self.selected_square = clicked_pos
                # Get possible moves based on piece type
                if hasattr(piece, 'get_possible_moves'):
                    if piece.__class__.__name__ == 'Pawn':
                        self.highlighted_moves = piece.get_possible_moves(self.game.board, self.game.en_passant_target)
                    elif piece.__class__.__name__ == 'King':
                        self.highlighted_moves = piece.get_possible_moves(self.game.board, check_castling=True)
                    else:
                        self.highlighted_moves = piece.get_possible_moves(self.game.board)
                else:
                    self.highlighted_moves = []
                # Filter out moves that would put king in check
                self.highlighted_moves = [
                    move for move in self.highlighted_moves
                    if not self.game.would_be_in_check_after_move(
                        clicked_pos, move, self.game.current_player
                    )
                ]
                self.update_board()
        else:
            # Try to move the selected piece
            if clicked_pos == self.selected_square:
                # Deselect
                self.selected_square = None
                self.highlighted_moves = []
                self.update_board()
            else:
                # Attempt to move
                success, message = self.game.move_piece(self.selected_square, clicked_pos)
                
                if success:
                    # Check for pawn promotion
                    piece = self.game.get_piece_at(clicked_pos)
                    if hasattr(piece, '__class__') and piece.__class__.__name__ == 'Pawn':
                        if (piece.color == 'white' and clicked_pos[0] == 0) or \
                           (piece.color == 'black' and clicked_pos[0] == 7):
                            self.handle_pawn_promotion(clicked_pos)
                    
                    self.selected_square = None
                    self.highlighted_moves = []
                    self.update_board()
                    
                    # Check for game over
                    if self.game.game_over:
                        if self.game.winner == 'draw':
                            messagebox.showinfo("Game Over", "The game ended in a draw!")
                        else:
                            messagebox.showinfo("Game Over", f"{self.game.winner.title()} wins!")
                    elif self.ai_mode and self.game.current_player == self.ai.color:
                        # It's AI's turn, trigger AI move
                        self.schedule_ai_move()
                else:
                    # Invalid move, try to select new piece
                    piece = self.game.get_piece_at(clicked_pos)
                    if piece and piece.color == self.game.current_player:
                        self.selected_square = clicked_pos
                        self.highlighted_moves = piece.get_possible_moves(self.game.board)
                        # Filter out moves that would put king in check
                        self.highlighted_moves = [
                            move for move in self.highlighted_moves
                            if not self.game.would_be_in_check_after_move(
                                clicked_pos, move, self.game.current_player
                            )
                        ]
                        self.update_board()
                    else:
                        # Show error message for invalid move
                        messagebox.showwarning("Invalid Move", message)
    
    def handle_pawn_promotion(self, position):
        """Handle pawn promotion dialog."""
        options = ["Queen", "Rook", "Bishop", "Knight"]
        
        promotion_window = tk.Toplevel(self.root)
        promotion_window.title("Pawn Promotion")
        promotion_window.geometry("300x200")
        promotion_window.resizable(False, False)
        promotion_window.grab_set()  # Make it modal
        
        # Center the window
        promotion_window.transient(self.root)
        
        tk.Label(
            promotion_window, 
            text="Choose promotion piece:", 
            font=("Arial", 12, "bold")
        ).pack(pady=20)
        
        selected_piece = tk.StringVar(value="Queen")
        
        for option in options:
            tk.Radiobutton(
                promotion_window,
                text=option,
                variable=selected_piece,
                value=option,
                font=("Arial", 11)
            ).pack(anchor="w", padx=50)
        
        def confirm_promotion():
            self.game.promote_pawn(position, selected_piece.get())
            promotion_window.destroy()
            self.update_board()
        
        tk.Button(
            promotion_window,
            text="Confirm",
            command=confirm_promotion,
            font=("Arial", 11)
        ).pack(pady=20)
        
        # Wait for the window to close
        self.root.wait_window(promotion_window)
    
    def schedule_ai_move(self):
        """Schedule AI move to be executed in a separate thread."""
        if self.ai_thinking or self.game.game_over:
            return
        
        self.ai_thinking = True
        self.update_status()
        
        # Execute AI move in a separate thread to avoid blocking GUI
        ai_thread = threading.Thread(target=self.execute_ai_move, daemon=True)
        ai_thread.start()
    
    def execute_ai_move(self):
        """Execute AI move in a separate thread."""
        try:
            # Add a small delay to make AI "thinking" visible
            time.sleep(0.5)
            
            # Get AI move
            success, message, move = self.ai.make_move(self.game)
            
            if success and move:
                # Schedule GUI update on main thread
                self.root.after(0, lambda: self.handle_ai_move_result(success, message, move))
            else:
                self.root.after(0, lambda: self.handle_ai_move_result(False, message, None))
        except Exception as e:
            self.root.after(0, lambda: self.handle_ai_move_result(False, f"AI Error: {e}", None))
    
    def handle_ai_move_result(self, success, message, move):
        """Handle the result of AI move on the main thread."""
        self.ai_thinking = False
        
        if success and move:
            # Update board display
            self.update_board()
            
            # Check for game over
            if self.game.game_over:
                if self.game.winner == 'draw':
                    messagebox.showinfo("Game Over", "The game ended in a draw!")
                else:
                    messagebox.showinfo("Game Over", f"{self.game.winner.title()} wins!")
        else:
            # AI couldn't make a move (shouldn't happen normally)
            messagebox.showerror("AI Error", f"AI failed to make a move: {message}")
            self.update_status()
    
    def reset_game(self):
        """Reset the game to initial state."""
        result = messagebox.askyesno("New Game", "Are you sure you want to start a new game?")
        if result:
            self.game.reset_game()
            self.selected_square = None
            self.highlighted_moves = []
            self.ai_thinking = False
            self.update_board()
    
    def run(self):
        """Start the GUI main loop."""
        self.root.mainloop()

if __name__ == "__main__":
    gui = ChessGUI()
    gui.run()
