"""
Console-based Chess Game

A text-based interface for playing chess in the terminal.
"""

from chess_game import ChessGame
import sys

class ChessConsole:
    """Console interface for the chess game."""
    
    def __init__(self):
        self.game = ChessGame()
    
    def parse_position(self, pos_str):
        """Parse a chess position like 'e2' into (row, col) coordinates."""
        if len(pos_str) != 2:
            return None
        
        file_char = pos_str[0].lower()
        rank_char = pos_str[1]
        
        if file_char < 'a' or file_char > 'h':
            return None
        if rank_char < '1' or rank_char > '8':
            return None
        
        col = ord(file_char) - ord('a')
        row = 8 - int(rank_char)
        
        return (row, col)
    
    def position_to_string(self, pos):
        """Convert (row, col) coordinates to chess notation like 'e2'."""
        row, col = pos
        file_char = chr(ord('a') + col)
        rank_char = str(8 - row)
        return file_char + rank_char
    
    def get_move_input(self):
        """Get move input from the player."""
        while True:
            try:
                move_str = input(f"{self.game.current_player.title()} to move. Enter move (e.g., 'e2 e4') or 'quit': ").strip()
                
                if move_str.lower() == 'quit':
                    return None, None
                
                if move_str.lower() == 'help':
                    self.show_help()
                    continue
                
                parts = move_str.split()
                if len(parts) != 2:
                    print("Invalid input. Please enter move as 'from to' (e.g., 'e2 e4')")
                    continue
                
                from_pos = self.parse_position(parts[0])
                to_pos = self.parse_position(parts[1])
                
                if from_pos is None or to_pos is None:
                    print("Invalid position format. Use chess notation (e.g., 'e2', 'a1')")
                    continue
                
                return from_pos, to_pos
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                return None, None
            except EOFError:
                print("\nGoodbye!")
                return None, None
    
    def show_help(self):
        """Show help information."""
        print("\nChess Game Help:")
        print("=" * 40)
        print("How to play:")
        print("1. Enter moves in the format 'from to' (e.g., 'e2 e4')")
        print("2. Positions are in standard chess notation:")
        print("   - Files (columns): a-h (left to right)")
        print("   - Ranks (rows): 1-8 (bottom to top for white)")
        print("3. Special commands:")
        print("   - 'quit': Exit the game")
        print("   - 'help': Show this help")
        print("\nChess Pieces:")
        print("♔ ♕ ♖ ♗ ♘ ♙ - White pieces")
        print("♚ ♛ ♜ ♝ ♞ ♟ - Black pieces")
        print("=" * 40)
    
    def show_possible_moves(self, position):
        """Show possible moves for a piece at the given position."""
        piece = self.game.get_piece_at(position)
        if not piece:
            return
        
        moves = piece.get_possible_moves(self.game.board)
        legal_moves = [move for move in moves 
                      if not self.game.would_be_in_check_after_move(position, move, piece.color)]
        
        if legal_moves:
            move_strings = [self.position_to_string(move) for move in legal_moves]
            print(f"Possible moves for {piece.symbol} at {self.position_to_string(position)}: {', '.join(move_strings)}")
        else:
            print(f"No legal moves for {piece.symbol} at {self.position_to_string(position)}")
    
    def run(self):
        """Run the console chess game."""
        print("Console Chess Game")
        print("=" * 50)
        print("Enter 'help' for instructions")
        print()
        
        while not self.game.game_over:
            # Display the board
            self.game.print_board()
            
            # Get player move
            from_pos, to_pos = self.get_move_input()
            
            if from_pos is None:  # Player wants to quit
                break
            
            # Try to make the move
            success, message = self.game.move_piece(from_pos, to_pos)
            
            if not success:
                print(f"Invalid move: {message}")
                # Show possible moves for the selected piece
                piece = self.game.get_piece_at(from_pos)
                if piece and piece.color == self.game.current_player:
                    self.show_possible_moves(from_pos)
                print()
            else:
                print(f"Move successful: {self.position_to_string(from_pos)} -> {self.position_to_string(to_pos)}")
                print()
        
        # Game over
        if self.game.game_over:
            self.game.print_board()
            if self.game.winner == 'draw':
                print("Game ended in a draw!")
            else:
                print(f"Congratulations! {self.game.winner.title()} wins!")

def main():
    """Main function for console chess."""
    try:
        game = ChessConsole()
        game.run()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
