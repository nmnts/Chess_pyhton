"""
Main chess game logic and board management.
"""

from chess_pieces import Pawn, Rook, Knight, Bishop, Queen, King
import copy

class ChessGame:
    """Main chess game class handling game state and logic."""
    
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.current_player = 'white'
        self.game_over = False
        self.winner = None
        self.in_check = {'white': False, 'black': False}
        self.move_history = []
        self.captured_pieces = {'white': [], 'black': []}
        self.en_passant_target = None  # Position where en passant capture is possible
        
        # Initialize the board
        self.setup_board()
        
    def setup_board(self):
        """Set up the initial chess board position."""
        # Place pawns
        for col in range(8):
            self.board[1][col] = Pawn('black', (1, col))
            self.board[6][col] = Pawn('white', (6, col))
        
        # Place other pieces
        piece_order = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        
        for col, piece_class in enumerate(piece_order):
            self.board[0][col] = piece_class('black', (0, col))
            self.board[7][col] = piece_class('white', (7, col))
    
    def get_piece_at(self, position):
        """Get the piece at a given position."""
        row, col = position
        if 0 <= row < 8 and 0 <= col < 8:
            return self.board[row][col]
        return None
    
    def move_piece(self, from_pos, to_pos):
        """Move a piece from one position to another."""
        piece = self.get_piece_at(from_pos)
        
        if not piece:
            return False, "No piece at starting position"
        
        if piece.color != self.current_player:
            return False, "Not your piece"
        
        # Check if the move is valid
        if not self.is_valid_move(from_pos, to_pos):
            return False, "Invalid move"
        
        # Check if move would put own king in check
        if self.would_be_in_check_after_move(from_pos, to_pos, self.current_player):
            return False, "Move would put king in check"
        
        # Capture piece if present
        captured_piece = self.get_piece_at(to_pos)
        if captured_piece:
            self.captured_pieces[captured_piece.color].append(captured_piece)
        
        # Make the move
        self.board[to_pos[0]][to_pos[1]] = piece
        self.board[from_pos[0]][from_pos[1]] = None
        piece.move_to(to_pos)
        
        # Record the move
        self.move_history.append((from_pos, to_pos, captured_piece))
        
        # Check for pawn promotion
        if isinstance(piece, Pawn):
            if (piece.color == 'white' and to_pos[0] == 0) or \
               (piece.color == 'black' and to_pos[0] == 7):
                self.promote_pawn(to_pos)
        
        # Update game state
        self.update_check_status()
        
        # Check for checkmate or stalemate
        if self.is_checkmate(self.get_opponent()):
            self.game_over = True
            self.winner = self.current_player
        elif self.is_stalemate(self.get_opponent()):
            self.game_over = True
            self.winner = 'draw'
        
        # Switch turns
        self.current_player = self.get_opponent()
        
        return True, "Move successful"
    
    def is_valid_move(self, from_pos, to_pos):
        """Check if a move is valid according to piece rules."""
        piece = self.get_piece_at(from_pos)
        if not piece:
            return False
        
        return piece.is_valid_move(to_pos, self.board)
    
    def update_check_status(self):
        """Update the check status for both players."""
        self.in_check['white'] = self.is_in_check('white')
        self.in_check['black'] = self.is_in_check('black')
    
    def is_in_check(self, color):
        """Check if the given color's king is in check."""
        king_pos = self.find_king(color)
        if not king_pos:
            return False
        
        opponent_color = 'black' if color == 'white' else 'white'
        
        # Check if any opponent piece can attack the king
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece.color == opponent_color:
                    if king_pos in piece.get_possible_moves(self.board):
                        return True
        
        return False
    
    def find_king(self, color):
        """Find the position of the king for the given color."""
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if isinstance(piece, King) and piece.color == color:
                    return (row, col)
        return None
    
    def would_be_in_check_after_move(self, from_pos, to_pos, color):
        """Check if making a move would put the player's king in check."""
        # Make a temporary move
        original_board = copy.deepcopy(self.board)
        
        piece = self.get_piece_at(from_pos)
        self.board[to_pos[0]][to_pos[1]] = piece
        self.board[from_pos[0]][from_pos[1]] = None
        piece.position = to_pos
        
        # Check if king would be in check
        in_check = self.is_in_check(color)
        
        # Restore the board
        self.board = original_board
        
        return in_check
    
    def get_all_possible_moves(self, color):
        """Get all possible legal moves for a given color."""
        moves = []
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece.color == color:
                    piece_moves = piece.get_possible_moves(self.board)
                    for move in piece_moves:
                        if not self.would_be_in_check_after_move((row, col), move, color):
                            moves.append(((row, col), move))
        return moves
    
    def is_checkmate(self, color):
        """Check if the given color is in checkmate."""
        if not self.is_in_check(color):
            return False
        
        return len(self.get_all_possible_moves(color)) == 0
    
    def is_stalemate(self, color):
        """Check if the given color is in stalemate."""
        if self.is_in_check(color):
            return False
        
        return len(self.get_all_possible_moves(color)) == 0
    
    def promote_pawn(self, position, promotion_piece='Queen'):
        """Promote a pawn to another piece."""
        pawn = self.get_piece_at(position)
        if not isinstance(pawn, Pawn):
            return
        
        # Replace pawn with promoted piece
        piece_classes = {
            'Queen': Queen,
            'Rook': Rook,
            'Bishop': Bishop,
            'Knight': Knight
        }
        
        if promotion_piece in piece_classes:
            new_piece = piece_classes[promotion_piece](pawn.color, position)
            new_piece.has_moved = True
            self.board[position[0]][position[1]] = new_piece
    
    def get_opponent(self):
        """Get the opponent's color."""
        return 'black' if self.current_player == 'white' else 'white'
    
    def get_board_state(self):
        """Get the current board state as a 2D array of piece symbols."""
        board_state = []
        for row in range(8):
            board_row = []
            for col in range(8):
                piece = self.board[row][col]
                if piece:
                    board_row.append(piece.symbol)
                else:
                    board_row.append(' ')
            board_state.append(board_row)
        return board_state
    
    def print_board(self):
        """Print the current board state to console."""
        print("\n  a b c d e f g h")
        for row in range(8):
            print(f"{8-row} ", end="")
            for col in range(8):
                piece = self.board[row][col]
                symbol = piece.symbol if piece else '·'
                print(f"{symbol} ", end="")
            print(f"{8-row}")
        print("  a b c d e f g h\n")
        
        print(f"Current player: {self.current_player}")
        if self.in_check[self.current_player]:
            print(f"{self.current_player} is in check!")
        if self.game_over:
            if self.winner == 'draw':
                print("Game ended in a draw!")
            else:
                print(f"{self.winner} wins!")
    
    def reset_game(self):
        """Reset the game to initial state."""
        self.__init__()
