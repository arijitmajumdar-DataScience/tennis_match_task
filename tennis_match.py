"""
Tennis Match Scorer
Determines the winner of a single-set tennis match from a sequence of point winners
"""

def play_game(points, index, is_tiebreak = False):
    """
    Plays through a single game (or tiebreak) starting at the given index
    Returns (winner, next_index) where winner is 'A' or 'B'.
    """
    score = {'A': 0, 'B': 0}

    while index < len(points):
        winner = points[index]
        score[winner] += 1
        index += 1

        if is_tiebreak:
            # tiebreak: first to 7, must lead by 2
            if score['A'] >= 7 or score['B'] >= 7:
                if abs(score['A'] - score['B']) >= 2:
                    return ('A' if score['A'] > score['B'] else 'B', index)
        
        else:
            # Regular game: need 4 points to win, must lead by 2 after deduce
            if score['A'] >= 4 or score['B'] >= 4:
                if abs(score['A'] - score['B']) >= 2:
                    return ('A' if score['A'] > score['B'] else 'B', index)
    
    # Should never reach here with valid input
    return (None, index)

def play_set(points):
    """
    Simulates a full set from the point sequence.
    Returns the match winner and final game score.
    """
    games = {'A': 0, 'B': 0}
    index = 0

    while index < len(points):
        # Check if we need a tiebreak
        is_tiebreak = (games['A'] == 6 and games['B'] == 6)
        game_winner, index = play_game(points, index, is_tiebreak)
        games[game_winner] += 1

        # check if set is won
        if is_tiebreak:
            # Tiebreak always decides the set (winner gets 7th game)
            return game_winner, f"{games['A']}-{games['B']}"
        
        if games[game_winner] >= 6:
            if games[game_winner] - games['A' if game_winner == 'B' else 'B'] >= 2:
                return game_winner, f"{games['A']}-{games['B']}"
            
    return None, f"{games['A']}-{games['B']}"

def determine_winner(points):
    """
    Main entry point. Takes a list of point winners and
    returns the match winner along with the final score.
    """
    winner, score = play_set(points)
    return winner, score


if __name__ == "__main__":
    sample = ["A", "A", "A", "A",         # game 1: A wins (4-0)
              "A", "A", "A", "A",         # game 2: A wins (4-0)
              "A", "A", "A", "A",         # game 3: A wins (4-0)
              "A", "A", "A", "A",         # game 4: A wins (4-0)
              "A", "A", "A", "A",         # game 5: A wins (4-0)
              "A", "A", "A", "A"]         # game 6: A wins (4-0) -> set 6-0

    winner, score = determine_winner(sample)
    print(f"Winner: Player {winner}")
    print(f"Final score: {score}")



