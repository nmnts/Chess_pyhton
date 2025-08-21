"""
Chess piece classes with movement logic.
"""

class ChessPiece:
    """Base class for all chess pieces."""
    
    def __init__(self, color, position):
        self.color = color  # 'white' or 'black'
        self.position = position  # (row, col) tuple
        self.has_moved = False
        
    def get_possible_moves(self, board):
        """Return list of possible moves for this piece."""
        raise NotImplementedError
        
    def is_valid_move(self, new_position, board):
        """Check if a move to new_position is valid."""
        return new_position in self.get_possible_moves(board)
        
    def move_to(self, new_position):
        """Move piece to new position."""
        self.position = new_position
        self.has_moved = True

class Pawn(ChessPiece):
    """Pawn piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♟' if color == 'black' else '♙'
        
    def get_possible_moves(self, board, en_passant_target=None):
        moves = []
        row, col = self.position
        direction = -1 if self.color == 'white' else 1
        
        # Forward moves
        new_row = row + direction
        if 0 <= new_row < 8 and board[new_row][col] is None:
            moves.append((new_row, col))
            
            # Two squares forward from starting position
            if not self.has_moved:
                new_row = row + 2 * direction
                if 0 <= new_row < 8 and board[new_row][col] is None:
                    moves.append((new_row, col))
        
        # Diagonal captures
        for dc in [-1, 1]:
            new_row, new_col = row + direction, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target is not None and target.color != self.color:
                    moves.append((new_row, new_col))
                # En passant capture
                elif en_passant_target and (new_row, new_col) == en_passant_target:
                    moves.append((new_row, new_col))
        
        return moves

class Rook(ChessPiece):
    """Rook piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♜' if color == 'black' else '♖'
        
    def get_possible_moves(self, board):
        moves = []
        row, col = self.position
        
        # Horizontal and vertical directions
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + i * dr, col + i * dc
                if not (0 <= new_row < 8 and 0 <= new_col < 8):
                    break
                    
                target = board[new_row][new_col]
                if target is None:
                    moves.append((new_row, new_col))
                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                    
        return moves

class Knight(ChessPiece):
    """Knight piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♞' if color == 'black' else '♘'
        
    def get_possible_moves(self, board):
        moves = []
        row, col = self.position
        
        # Knight moves in L-shape
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                       (1, -2), (1, 2), (2, -1), (2, 1)]
        
        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target is None or target.color != self.color:
                    moves.append((new_row, new_col))
                    
        return moves

class Bishop(ChessPiece):
    """Bishop piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♝' if color == 'black' else '♗'
        
    def get_possible_moves(self, board):
        moves = []
        row, col = self.position
        
        # Diagonal directions
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + i * dr, col + i * dc
                if not (0 <= new_row < 8 and 0 <= new_col < 8):
                    break
                    
                target = board[new_row][new_col]
                if target is None:
                    moves.append((new_row, new_col))
                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                    
        return moves

class Queen(ChessPiece):
    """Queen piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♛' if color == 'black' else '♕'
        
    def get_possible_moves(self, board):
        moves = []
        row, col = self.position
        
        # All 8 directions (rook + bishop)
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0),
                     (1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                new_row, new_col = row + i * dr, col + i * dc
                if not (0 <= new_row < 8 and 0 <= new_col < 8):
                    break
                    
                target = board[new_row][new_col]
                if target is None:
                    moves.append((new_row, new_col))
                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                    
        return moves

class King(ChessPiece):
    """King piece implementation."""
    
    def __init__(self, color, position):
        super().__init__(color, position)
        self.symbol = '♚' if color == 'black' else '♔'
        
    def get_possible_moves(self, board, check_castling=False):
        moves = []
        row, col = self.position
        
        # King moves one square in any direction
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0),
                     (1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board[new_row][new_col]
                if target is None or target.color != self.color:
                    moves.append((new_row, new_col))
        
        # Castling moves (if requested)
        if check_castling and not self.has_moved:
            # Kingside castling
            if (col + 3 < 8 and board[row][col + 1] is None and board[row][col + 2] is None and 
                board[row][col + 3] is not None and board[row][col + 3].__class__.__name__ == 'Rook' and 
                not board[row][col + 3].has_moved):
                moves.append((row, col + 2))
            
            # Queenside castling
            if (col - 4 >= 0 and board[row][col - 1] is None and board[row][col - 2] is None and 
                board[row][col - 3] is None and board[row][col - 4] is not None and 
                board[row][col - 4].__class__.__name__ == 'Rook' and not board[row][col - 4].has_moved):
                moves.append((row, col - 2))
                    
        return moves
