# This entrypoint file to be used in development. Start by reading README.md
from RPS_game import play, mrugesh, abbey, quincy, kris, human, random_player
from RPS import player
from unittest import main

# Test against all bots
#print("Testing AI player against all bots...")
#print("=" * 50)
#play(player, quincy, 1000)
#play(player, abbey, 1000)   
#play(player, kris, 1000)
#play(player, mrugesh, 1000)
#print("=" * 50)

# Interactive game: Human vs AI
def play_interactive():
    """Play best of 10 against the AI prediction bot"""
    print("\n" + "=" * 50)
    print("ROCK PAPER SCISSORS - YOU vs AI")
    print("Best of 10 rounds!")
    print("=" * 50)
    print("Type 'Rock', 'Paper', or 'Scissors' (or just 'R', 'P', 'S')")
    print("=" * 50 + "\n")
    
    human_score = 0
    ai_score = 0
    rounds_played = 0
    
    # Reset AI history
    ai_history = []
    human_history = []
    
    # Winning conditions
    beats = {'R': 'S', 'P': 'R', 'S': 'P'}
    full_names = {'R': 'Rock', 'P': 'Paper', 'S': 'Scissors'}
    
    while rounds_played < 12:
        print(f"\n--- Round {rounds_played + 1} ---")
        print(f"Score: You {human_score} - {ai_score} AI")
        
        # Get human input with validation loop
        while True:
            try:
                user_input = input("\nYour move: ").strip().upper()
                
                # Check if input is empty
                if len(user_input) == 0:
                    print("❌ Invalid! Please enter Rock, Paper, or Scissors.")
                    continue
                
                # Take first letter
                human_move = user_input[0]
                
                # Validate input
                if human_move not in ['R', 'P', 'S']:
                    print("❌ Invalid move! Please enter Rock (R), Paper (P), or Scissors (S).")
                    continue
                
                # Valid input, break out of validation loop
                break
                
            except Exception as e:
                print(f"❌ Error: {e}. Please try again.")
                continue
        
        # Get AI prediction with error handling
        try:
            if rounds_played == 0:
                ai_move = player("", ai_history)
            else:
                ai_move = player(human_history[-1], ai_history)
        except Exception as e:
            print(f"AI error: {e}. Using random move.")
            import random
            ai_move = random.choice(['R', 'P', 'S'])
        
        # Store moves
        human_history.append(human_move)
        
        # Determine winner
        print(f"\nYou played: {full_names[human_move]}")
        print(f"AI played: {full_names[ai_move]}")
        
        if human_move == ai_move:
            print("🤝 It's a tie!")
        elif beats[human_move] == ai_move:
            print("🎉 You win this round!")
            human_score += 1
        else:
            print("🤖 AI wins this round!")
            ai_score += 1
        
        rounds_played += 1
    
    # Final results
    print("\n" + "=" * 50)
    print("GAME OVER!")
    print("=" * 50)
    print(f"Final Score: You {human_score} - {ai_score} AI")
    
    if human_score > ai_score:
        print("🏆 CONGRATULATIONS! You beat the AI!")
    elif ai_score > human_score:
        print("🤖 The AI wins! Better luck next time!")
    else:
        print("🤝 It's a tie! Well played!")
    
    print("=" * 50 + "\n")
    
    # Calculate win percentage
    human_percent = (human_score / 10) * 100
    ai_percent = (ai_score / 10) * 100
    print(f"Your win rate: {human_percent:.0f}%")
    print(f"AI win rate: {ai_percent:.0f}%")
    print("=" * 50)

# Run the interactive game
play_interactive()