"""
Test suite for tennis match scorer.
Covers standard games, deuce, tiebreak, and edge cases.
"""

from tennis import determine_winner
import time


def test_straight_set_6_0():
    """A wins every point. 6-0 bagel."""
    points = ["A"] * 4 * 6  # 24 points, 6 games, no resistance
    winner, score = determine_winner(points)
    assert winner == "A", f"Expected A, got {winner}"
    assert score == "6-0", f"Expected 6-0, got {score}"


def test_straight_set_6_0_for_b():
    """B dominates completely."""
    points = ["B"] * 4 * 6
    winner, score = determine_winner(points)
    assert winner == "B"
    assert score == "0-6"


def test_set_6_4():
    """A wins 6, B wins 4. No tiebreak needed."""
    # A wins 6 games cleanly, B wins 4 games cleanly
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # pattern: A, B, A, B, A, B, A, B, A, A -> 6-4
    points = (a_game + b_game) * 4 + a_game + a_game
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "6-4"


def test_set_7_5():
    """Score goes to 5-5, then A wins 2 more."""
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # alternate until 5-5, then A wins 2
    points = (a_game + b_game) * 5 + a_game + a_game
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "7-5"


def test_deuce_game():
    """A game that goes to deuce, then A wins."""
    # both reach 40 (3 points each), then A wins 2 in a row
    game_with_deuce = ["A", "B", "A", "B", "A", "B",  # 3-3 (deuce)
                       "A", "A"]                        # A takes 2 straight
    # use this game once, then A wins 5 more clean games
    points = game_with_deuce + ["A"] * 4 * 5
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "6-0"


def test_extended_deuce():
    """Deuce goes back and forth multiple times before someone wins."""
    # reach deuce (3-3), then: B, A, B, A (back to deuce twice), then A, A wins
    game = ["A", "B", "A", "B", "A", "B",  # 3-3 deuce
            "B", "A",                        # B advantage, back to deuce
            "B", "A",                        # B advantage, back to deuce again
            "A", "A"]                        # A finally takes it
    points = game + ["A"] * 4 * 5
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "6-0"


def test_tiebreak_7_6():
    """Score reaches 6-6, tiebreak decides it."""
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # alternate to reach 6-6
    tiebreak = ["A"] * 7  # A wins tiebreak 7-0
    points = (a_game + b_game) * 6 + tiebreak
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "7-6"


def test_tiebreak_extended():
    """Tiebreak goes past 7 due to 2-point rule."""
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # reach 6-6, then tiebreak: 6-6 in tiebreak, then B wins 2
    tiebreak = (["A", "B"] * 6 +  # 6-6 in tiebreak
                ["B", "B"])         # B wins 8-6
    points = (a_game + b_game) * 6 + tiebreak
    winner, score = determine_winner(points)
    assert winner == "B"
    assert score == "6-7"


def test_tiebreak_long_rally():
    """Tiebreak goes to something like 15-13."""
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # reach 6-6, tiebreak: alternate to 13-13, then A wins 2
    tiebreak = ["A", "B"] * 13 + ["A", "A"]  # 15-13
    points = (a_game + b_game) * 6 + tiebreak
    winner, score = determine_winner(points)
    assert winner == "A"
    assert score == "7-6"


def test_b_wins_7_5():
    """B wins the set 7-5."""
    a_game = ["A"] * 4
    b_game = ["B"] * 4
    # B leads, A catches up, B finishes
    points = (b_game + a_game) * 5 + b_game + b_game
    winner, score = determine_winner(points)
    assert winner == "B"
    assert score == "5-7"


def run_all_tests():
    """Run all tests and report results."""
    tests = [
        test_straight_set_6_0,
        test_straight_set_6_0_for_b,
        test_set_6_4,
        test_set_7_5,
        test_deuce_game,
        test_extended_deuce,
        test_tiebreak_7_6,
        test_tiebreak_extended,
        test_tiebreak_long_rally,
        test_b_wins_7_5,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            print(f"  PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"  FAIL: {test.__name__} -> {e}")
            failed += 1

    print(f"\nResults: {passed} passed, {failed} failed, {len(tests)} total")


if __name__ == "__main__":
    start = time.perf_counter()
    run_all_tests()
    elapsed = (time.perf_counter() - start) * 1000
    print(f"\nCompleted in {elapsed:.3f} ms")

