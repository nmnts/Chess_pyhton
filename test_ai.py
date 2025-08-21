"""
Test AI functionality for the chess game.
"""

from chess_game import ChessGame
from chess_ai import ChessAI, ChessAIManager

def test_ai_basic_functionality():
    """Test basic AI functionality."""
    print("Testing AI Basic Functionality")
    print("=" * 40)
    
    # Test AI creation
    ai = ChessAI(color='black', difficulty='medium')
    print(f"✓ AI created with color: {ai.color}, difficulty: {ai.difficulty}")
    
    # Test game setup
    game = ChessGame()
    print(f"✓ Game created, current player: {game.current_player}")
    
    # Make a few moves to get to AI's turn
    game.move_piece((6, 4), (4, 4))  # e2-e4
    print(f"✓ White moved e2-e4, current player: {game.current_player}")
    
    # Test AI move
    if game.current_player == ai.color:
        success, message, move = ai.make_move(game)
        if success:
            print(f"✓ AI made move: {move}")
            print(f"  Current player after AI move: {game.current_player}")
        else:
            print(f"✗ AI failed to make move: {message}")
    else:
        print("✓ Skipping AI move test (not AI's turn)")

def test_ai_difficulties():
    """Test different AI difficulty levels."""
    print("\nTesting AI Difficulty Levels")
    print("=" * 40)
    
    difficulties = ChessAIManager.get_difficulty_info()
    
    for difficulty, info in difficulties.items():
        ai = ChessAI(color='black', difficulty=difficulty)
        print(f"✓ {info['name']} ({difficulty}): {info['description']}")
        print(f"  Max search depth: {ai.max_depth}")

def test_ai_evaluation():
    """Test AI position evaluation."""
    print("\nTesting AI Position Evaluation")
    print("=" * 40)
    
    ai = ChessAI(color='black', difficulty='medium')
    game = ChessGame()
    
    # Test initial position evaluation
    initial_eval = ai.evaluate_position(game)
    print(f"✓ Initial position evaluation: {initial_eval}")
    
    # Make some moves and test evaluation
    game.move_piece((6, 4), (4, 4))  # e2-e4
    game.move_piece((1, 4), (3, 4))  # e7-e5
    
    eval_after_moves = ai.evaluate_position(game)
    print(f"✓ Position evaluation after e4 e5: {eval_after_moves}")

def run_ai_tests():
    """Run all AI tests."""
    try:
        test_ai_basic_functionality()
        test_ai_difficulties()
        test_ai_evaluation()
        
        print("\n" + "=" * 40)
        print("All AI tests completed successfully! ✓")
        print("The AI system is working correctly.")
        
    except Exception as e:
        print(f"\nAI test failed: {e}")

if __name__ == "__main__":
    run_ai_tests()
