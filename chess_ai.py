"""
Chess AI Engine with Minimax Algorithm

Implements different difficulty levels and position evaluation for computer opponent.
"""

import random
import copy
from chess_pieces import Pawn, Rook, Knight, Bishop, Queen, King

class ChessAI:
    """Chess AI with minimax algorithm and position evaluation."""
    
    # Piece values for evaluation
    PIECE_VALUES = {
        'Pawn': 100,
        'Knight': 320,
        'Bishop': 330,
        'Rook': 500,
        'Queen': 900,
        'King': 20000
    }
    
    # Position bonuses for pieces (from white's perspective)
    POSITION_BONUSES = {
        'Pawn': [
            [0,  0,  0,  0,  0,  0,  0,  0],
            [50, 50, 50, 50, 50, 50, 50, 50],
            [10, 10, 20, 30, 30, 20, 10, 10],
            [5,  5, 10, 25, 25, 10,  5,  5],
            [0,  0,  0, 20, 20,  0,  0,  0],
            [5, -5,-10,  0,  0,-10, -5,  5],
            [5, 10, 10,-20,-20, 10, 10,  5],
            [0,  0,  0,  0,  0,  0,  0,  0]
        ],
        'Knight': [
            [-50,-40,-30,-30,-30,-30,-40,-50],
            [-40,-20,  0,  0,  0,  0,-20,-40],
            [-30,  0, 10, 15, 15, 10,  0,-30],
            [-30,  5, 15, 20, 20, 15,  5,-30],
            [-30,  0, 15, 20, 20, 15,  0,-30],
            [-30,  5, 10, 15, 15, 10,  5,-30],
            [-40,-20,  0,  5,  5,  0,-20,-40],
            [-50,-40,-30,-30,-30,-30,-40,-50]
        ],
        'Bishop': [
            [-20,-10,-10,-10,-10,-10,-10,-20],
            [-10,  0,  0,  0,  0,  0,  0,-10],
            [-10,  0,  5, 10, 10,  5,  0,-10],
            [-10,  5,  5, 10, 10,  5,  5,-10],
            [-10,  0, 10, 10, 10, 10,  0,-10],
            [-10, 10, 10, 10, 10, 10, 10,-10],
            [-10,  5,  0,  0,  0,  0,  5,-10],
            [-20,-10,-10,-10,-10,-10,-10,-20]
        ],
        'Rook': [
            [0,  0,  0,  0,  0,  0,  0,  0],
            [5, 10, 10, 10, 10, 10, 10,  5],
            [-5,  0,  0,  0,  0,  0,  0, -5],
            [-5,  0,  0,  0,  0,  0,  0, -5],
            [-5,  0,  0,  0,  0,  0,  0, -5],
            [-5,  0,  0,  0,  0,  0,  0, -5],
            [-5,  0,  0,  0,  0,  0,  0, -5],
            [0,  0,  0,  5,  5,  0,  0,  0]
        ],
        'Queen': [
            [-20,-10,-10, -5, -5,-10,-10,-20],
            [-10,  0,  0,  0,  0,  0,  0,-10],
            [-10,  0,  5,  5,  5,  5,  0,-10],
            [-5,  0,  5,  5,  5,  5,  0, -5],
            [0,  0,  5,  5,  5,  5,  0, -5],
            [-10,  5,  5,  5,  5,  5,  0,-10],
            [-10,  0,  5,  0,  0,  0,  0,-10],
            [-20,-10,-10, -5, -5,-10,-10,-20]
        ],
        'King': [
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-30,-40,-40,-50,-50,-40,-40,-30],
            [-20,-30,-30,-40,-40,-30,-30,-20],
            [-10,-20,-20,-20,-20,-20,-20,-10],
            [20, 20,  0,  0,  0,  0, 20, 20],
            [20, 30, 10,  0,  0, 10, 30, 20]
        ]
    }
    
    def __init__(self, color='black', difficulty='medium'):
        self.color = color
        self.difficulty = difficulty
        self.max_depth = self._get_max_depth()
        
    def _get_max_depth(self):
        """Get search depth based on difficulty."""
        depths = {
            'easy': 2,
            'medium': 3,
            'hard': 4
        }
        return depths.get(self.difficulty, 3)
    
    def evaluate_position(self, game):
        """Evaluate the current position from AI's perspective."""
        if game.game_over:
            if game.winner == self.color:
                return 10000
            elif game.winner == 'draw':
                return 0
            else:
                return -10000
        
        score = 0
        
        for row in range(8):
            for col in range(8):
                piece = game.get_piece_at((row, col))
                if piece:
                    piece_value = self._evaluate_piece(piece, row, col)
                    if piece.color == self.color:
                        score += piece_value
                    else:
                        score -= piece_value
        
        # Add bonus for controlling center
        score += self._evaluate_center_control(game)
        
        # Add penalty/bonus for king safety
        score += self._evaluate_king_safety(game)
        
        return score
    
    def _evaluate_piece(self, piece, row, col):
        """Evaluate a single piece's value including position bonus."""
        piece_type = piece.__class__.__name__
        base_value = self.PIECE_VALUES.get(piece_type, 0)
        
        # Position bonus
        if piece_type in self.POSITION_BONUSES:
            position_table = self.POSITION_BONUSES[piece_type]
            if piece.color == 'black':
                # Flip the table for black pieces
                position_bonus = position_table[7 - row][col]
            else:
                position_bonus = position_table[row][col]
        else:
            position_bonus = 0
        
        return base_value + position_bonus
    
    def _evaluate_center_control(self, game):
        """Evaluate control of center squares."""
        center_squares = [(3, 3), (3, 4), (4, 3), (4, 4)]
        score = 0
        
        for row, col in center_squares:
            piece = game.get_piece_at((row, col))
            if piece:
                if piece.color == self.color:
                    score += 30
                else:
                    score -= 30
        
        return score
    
    def _evaluate_king_safety(self, game):
        """Evaluate king safety (simplified)."""
        score = 0
        
        # Penalty for being in check
        if game.in_check[self.color]:
            score -= 50
        
        opponent_color = 'white' if self.color == 'black' else 'black'
        if game.in_check[opponent_color]:
            score += 50
        
        return score
    
    def minimax(self, game, depth, maximizing_player, alpha=float('-inf'), beta=float('inf')):
        """Minimax algorithm with alpha-beta pruning."""
        if depth == 0 or game.game_over:
            return self.evaluate_position(game), None
        
        best_move = None
        
        if maximizing_player:
            max_eval = float('-inf')
            moves = game.get_all_possible_moves(self.color)
            
            # Add some randomness for easy difficulty
            if self.difficulty == 'easy':
                random.shuffle(moves)
            
            for from_pos, to_pos in moves:
                # Make a copy of the game to test the move
                game_copy = copy.deepcopy(game)
                success, _ = game_copy.move_piece(from_pos, to_pos)
                
                if success:
                    eval_score, _ = self.minimax(game_copy, depth - 1, False, alpha, beta)
                    
                    if eval_score > max_eval:
                        max_eval = eval_score
                        best_move = (from_pos, to_pos)
                    
                    alpha = max(alpha, eval_score)
                    if beta <= alpha:
                        break  # Alpha-beta pruning
            
            return max_eval, best_move
        
        else:
            min_eval = float('inf')
            opponent_color = 'white' if self.color == 'black' else 'black'
            moves = game.get_all_possible_moves(opponent_color)
            
            for from_pos, to_pos in moves:
                # Make a copy of the game to test the move
                game_copy = copy.deepcopy(game)
                success, _ = game_copy.move_piece(from_pos, to_pos)
                
                if success:
                    eval_score, _ = self.minimax(game_copy, depth - 1, True, alpha, beta)
                    min_eval = min(min_eval, eval_score)
                    
                    beta = min(beta, eval_score)
                    if beta <= alpha:
                        break  # Alpha-beta pruning
            
            return min_eval, None
    
    def get_best_move(self, game):
        """Get the best move for the current position."""
        if game.current_player != self.color:
            return None
        
        # For easy difficulty, sometimes make a random move
        if self.difficulty == 'easy' and random.random() < 0.3:
            moves = game.get_all_possible_moves(self.color)
            if moves:
                return random.choice(moves)
        
        _, best_move = self.minimax(game, self.max_depth, True)
        
        # Fallback to random move if no best move found
        if best_move is None:
            moves = game.get_all_possible_moves(self.color)
            if moves:
                return random.choice(moves)
        
        return best_move
    
    def make_move(self, game):
        """Make the AI's move on the game board."""
        move = self.get_best_move(game)
        if move:
            from_pos, to_pos = move
            success, message = game.move_piece(from_pos, to_pos)
            return success, message, move
        
        return False, "No valid moves available", None

class ChessAIManager:
    """Manager class for different AI personalities."""
    
    DIFFICULTIES = {
        'easy': {
            'name': 'Beginner Bot',
            'description': 'Makes occasional mistakes, good for learning'
        },
        'medium': {
            'name': 'Intermediate Bot',
            'description': 'Balanced gameplay with tactical awareness'
        },
        'hard': {
            'name': 'Expert Bot',
            'description': 'Strong tactical play, challenging opponent'
        }
    }
    
    @classmethod
    def create_ai(cls, color='black', difficulty='medium'):
        """Create an AI instance with specified parameters."""
        return ChessAI(color, difficulty)
    
    @classmethod
    def get_difficulty_info(cls):
        """Get information about available difficulty levels."""
        return cls.DIFFICULTIES
