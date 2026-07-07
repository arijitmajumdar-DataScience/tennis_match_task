# Tennis Match Scorer

A Python script that determines the winner of a single-set tennis match from a sequence of point winners.

---

## Problem Statement

Given an array like `["A", "A", "B", "A", "B", "B", "A", ...]` where each element represents which player won that point, determine who wins the match using real tennis scoring rules.

Rules to handle:
- Points in a game: 0 → 15 → 30 → 40 → game
- Deuce at 40-40, must win 2 consecutive points to take the game
- First to 6 games wins the set, but must lead by 2
- At 6-6, a tiebreak is played: first to 7 points, must lead by 2
- Match is a single set

---

## My Approach

I treated this as a state machine problem + point by point simulation. The input is a flat list of points, and I process them left to right, one at a time, never going back.

The solution has two layers:

### Layer 1: Game Scoring

A function called `play_game` reads points starting from a given index. It counts how many points each player has won in the current game. The game ends when:
- Someone has at least 4 points (or 7 in a tiebreak), AND
- They lead by at least 2 points

This single condition handles all cases:
- Clean win (4-0, 4-1, 4-2) — threshold met, lead of 2+
- Deuce (3-3) then one player gets 4-3 — threshold met but lead is only 1, so game continues
- Extended deuce (5-5, 6-6, etc.) — keeps going until someone pulls ahead by 2

No need for separate "deuce" or "advantage" variables. The math handles it.

### Layer 2: Set Scoring

A function called `play_set` calls `play_game` repeatedly. After each game, it checks:
- Does the winner have 6+ games?
- Do they lead by 2+ games?

If yes, set is over. If both players reach 6-6, the next game is played as a tiebreak (threshold becomes 7 instead of 4).

### Index Passing

Instead of slicing the array (which creates copies), I pass an index forward. `play_game` returns where it stopped reading, and the next game starts from there. Each point is touched exactly once.

---

## How to Run

Make sure you have Python latest version installed. No external libraries needed.

```bash
# run the main script with a sample match
python tennis_match.py

# run the test suite with execution time
python test_tennis_match.py
```

Both files must be in the same folder.

---

## Complexity Analysis

### Time: O(n)

Where n is the number of points in the input array. Every point is read exactly once in a single left-to-right pass. No nested loops over the input. No sorting. No searching. Just a linear scan.

### Space: O(1)

The only variables used are:
- Two integers for game score (points won by A and B in current game)
- Two integers for set score (games won by A and B)
- One index variable

These don't grow with input size. Whether the match has 24 points or 200 points, memory usage is the same.

---

## Key Design Insight

Deuce and tiebreak look like different rules on paper, but mathematically they are identical:

> "Keep playing until someone reaches a threshold AND leads by 2."

- Regular game: threshold = 4 points
- Tiebreak: threshold = 7 points

That's the only difference. So one function handles both, controlled by a single boolean flag `is_tiebreak`. This eliminates duplicated logic entirely.

---

## What I Considered But Did Not Do

### 1. Recursive Approach

Process points recursively, carrying state through function arguments.

How it would look:
```
solve(points, index, game_score_a, game_score_b, games_a, games_b):
    if set is won: return winner
    update scores based on points[index]
    if game is won: reset game scores, increment games
    return solve(points, index + 1, updated state...)
```

Why I didn't do it: Three reasons.
1. Python's default recursion limit is 1000. A match with many extended deuces could have 100+ points. Not a problem today, but it's a landmine.
2. Each recursive call adds a stack frame. That's memory overhead for no benefit.
3. Debugging recursive state is harder than stepping through a while loop.

The iterative approach does the same thing with zero risk and better readability.

### 2. Simulation with 15/30/40 Display Scoring

Track scores using the actual tennis display format (0, 15, 30, 40, advantage) instead of raw counts.

How it would look:
```
score_map = [0, 15, 30, 40]
display_a = score_map[points_a]
display_b = score_map[points_b]

if points_a >= 3 and points_b >= 3:
    handle deuce/advantage separately
```

Why I didn't do it: The 15/30/40 system is purely cosmetic. It exists for spectators, not for logic. Internally, "player has won 3 points" is all that matters. Adding the display mapping creates a translation layer that complicates the win condition without adding correctness. If I needed to print live scores during the match, I'd add this as a display-only layer on top — not bake it into the core logic.

---

## Why I Stopped Here

After implementing the solution, I ran 10 test cases covering:
- Clean sweeps (6-0 for both players)
- Normal sets (6-4, 7-5)
- Deuce games (single deuce, extended deuce with multiple bounces)
- Tiebreaks (clean tiebreak, extended tiebreak with 2-point rule, extreme 15-13 tiebreak)
- Both players winning (no bias toward A)

All 10 pass. Total execution time is under 1ms.

### Snippets:
python test_tennis_match.py
  PASS: test_straight_set_6_0
  PASS: test_straight_set_6_0_for_b
  PASS: test_set_6_4
  PASS: test_set_7_5
  PASS: test_deuce_game
  PASS: test_extended_deuce
  PASS: test_tiebreak_7_6
  PASS: test_tiebreak_extended
  PASS: test_tiebreak_long_rally
  PASS: test_b_wins_7_5

Results: 10 passed, 0 failed, 10 total

Completed in 0.971 ms

There is no performance bottleneck — the algorithm is already optimal at O(n). There is no correctness gap — every branch of the state machine is tested. There is no readability issue — the code is under 50 lines of actual logic.

Adding more architecture, more patterns, or more abstraction at this point would be solving problems that don't exist. I stopped because the solution is complete.

---

## Test Coverage

| Test | What it validates |
|------|-------------------|
| Straight 6-0 for A | Simplest possible set, no resistance from B |
| Straight 6-0 for B | Logic works symmetrically for both players |
| Set 6-4 | Normal set where winner needs exactly 2-game lead |
| Set 7-5 | Goes past 6 games, needs extra games to establish lead |
| Deuce game | Game reaches 40-40, winner takes 2 consecutive points |
| Extended deuce | Deuce bounces back and forth 3 times before resolving |
| Tiebreak 7-6 | Tiebreak triggers correctly when games reach 6-6 |
| Tiebreak extended | Tiebreak 2-point rule kicks in (winner takes it 8-6) |
| Tiebreak long rally | Extreme tiebreak going to 15-13 in points |
| B wins 7-5 | Score string displays correctly when B is the winner |

---

## Files in This Submission

| File | Purpose |
|------|---------|
| `tennis_match.py` | Main solution — state machine that processes points and returns winner |
| `test_tennis_match.py` | Test suite with 10 edge cases and execution timer |
| `README.md` | This file — approach, decisions, and reasoning |
