def player(prev_play, opponent_history=[]):
    """
    Adaptive RPS player that uses pattern recognition and multiple strategies
    to defeat different bot types.
    """
    
    # Initialize history tracking
    if not opponent_history:
        opponent_history.clear()
    
    # Add previous play to history
    if prev_play:
        opponent_history.append(prev_play)
    
    # Winning moves mapping
    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}
    
    # Not enough data - use a slightly biased starting move
    if len(opponent_history) < 2:
        return 'R'
    
    # Strategy 1: Detect frequency patterns (for simple frequency-based bots)
    def predict_frequency():
        if len(opponent_history) < 5:
            return None
        recent = opponent_history[-20:]
        counts = {'R': recent.count('R'), 'P': recent.count('P'), 'S': recent.count('S')}
        most_common = max(counts, key=counts.get)
        return ideal_response[most_common]
    
    # Strategy 2: Pattern matching (n-gram prediction)
    def predict_pattern(n=4):
        if len(opponent_history) < n + 1:
            return None
        
        # Look for the last n moves in history
        last_n = ''.join(opponent_history[-n:])
        
        # Find all occurrences of this pattern
        matches = []
        for i in range(len(opponent_history) - n):
            if ''.join(opponent_history[i:i+n]) == last_n:
                if i + n < len(opponent_history):
                    matches.append(opponent_history[i + n])
        
        if matches:
            # Predict the most common next move after this pattern
            counts = {'R': matches.count('R'), 'P': matches.count('P'), 'S': matches.count('S')}
            predicted = max(counts, key=counts.get)
            return ideal_response[predicted]
        return None
    
    # Strategy 3: Detect cyclic patterns
    def predict_cycle():
        if len(opponent_history) < 6:
            return None
        
        # Check for cycles of length 2-5
        for cycle_len in range(2, 6):
            if len(opponent_history) < cycle_len * 3:
                continue
            
            recent = opponent_history[-cycle_len:]
            prev_cycle = opponent_history[-cycle_len*2:-cycle_len]
            
            if recent == prev_cycle:
                # Cycle detected, predict next in sequence
                next_in_cycle = opponent_history[-cycle_len*2]
                return ideal_response[next_in_cycle]
        return None
    
    # Strategy 4: Counter-strategy (detect if opponent is countering us)
    def predict_counter(my_history):
        try:
            if len(my_history) < 3 or len(opponent_history) < 3:
                return None
            
            # Check if opponent is playing what beats our previous move
            counter_count = 0
            check_range = min(10, len(my_history), len(opponent_history))
            
            for i in range(1, check_range):
                if i < len(opponent_history) and (i + 1) <= len(my_history):
                    if opponent_history[-i] == ideal_response[my_history[-i-1]]:
                        counter_count += 1
            
            if counter_count >= 6:
                # Opponent is countering us, so counter their counter
                predicted_opponent = ideal_response[my_history[-1]]
                return ideal_response[predicted_opponent]
            return None
        except (IndexError, KeyError):
            return None
    
    # Strategy 5: Multi-level pattern matching (try different pattern lengths)
    def predict_multi_pattern():
        predictions = []
        weights = []
        
        for n in range(2, 6):
            pred = predict_pattern(n)
            if pred:
                predictions.append(pred)
                weights.append(n)  # Longer patterns get more weight
        
        if predictions:
            # Weight by pattern length and recency
            pred_counts = {}
            for i, pred in enumerate(predictions):
                pred_counts[pred] = pred_counts.get(pred, 0) + weights[i]
            
            return max(pred_counts, key=pred_counts.get)
        return None
    
    # Initialize my_history if needed
    if not hasattr(player, 'my_history'):
        player.my_history = []
    
    # Try strategies in order of sophistication
    guess = None
    
    try:
        # First, try cycle detection
        guess = predict_cycle()
        
        # Then try multi-pattern matching
        if not guess:
            guess = predict_multi_pattern()
        
        # Try counter-strategy detection
        if not guess and len(player.my_history) >= 3:
            guess = predict_counter(player.my_history)
        
        # Fall back to frequency analysis
        if not guess:
            guess = predict_frequency()
    except Exception:
        # If any strategy fails, continue to fallback
        pass
    
    # Default fallback
    if not guess:
        # Use a varied default based on history length
        defaults = ['R', 'P', 'S']
        guess = defaults[len(opponent_history) % 3]
    
    # Save our move
    player.my_history.append(guess)
    
    return guess