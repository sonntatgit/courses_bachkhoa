"""
Water Jug Problem Solver
========================
Given two jugs with capacities `capacity_a` and `capacity_b` liters,
and an unlimited water supply, find the minimum steps to measure
exactly `target` liters using BFS (Breadth-First Search).

Operations allowed:
  1. Fill jug A or jug B completely
  2. Empty jug A or jug B
  3. Pour from jug A to jug B (or vice versa) until one is full or the other is empty
"""

from collections import deque


def solve_water_jug(capacity_a: int, capacity_b: int, target: int):
    """
    Solve the water jug problem using BFS.

    Args:
        capacity_a: Maximum capacity of jug A
        capacity_b: Maximum capacity of jug B
        target:     The desired amount of water to measure

    Returns:
        A list of (jug_a, jug_b) tuples representing each step,
        or None if no solution exists.
    """
    if target > max(capacity_a, capacity_b):
        return None  # Target is impossible to reach

    # BFS setup
    start = (0, 0)
    queue = deque()
    queue.append((start, [start]))   # (current_state, path_so_far)
    visited = {start}

    while queue:
        (a, b), path = queue.popleft()

        # Check if we reached the target in either jug
        if a == target or b == target:
            return path

        # Generate all possible next states
        next_states = [
            (capacity_a, b),           # Fill jug A
            (a, capacity_b),           # Fill jug B
            (0, b),                    # Empty jug A
            (a, 0),                    # Empty jug B
            # Pour A → B
            (a - min(a, capacity_b - b),
             b + min(a, capacity_b - b)),
            # Pour B → A
            (a + min(b, capacity_a - a),
             b - min(b, capacity_a - a)),
        ]

        for state in next_states:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))

    return None  # No solution found


def print_solution(capacity_a: int, capacity_b: int, target: int):
    """Print the solution steps in a human-readable format."""
    print(f"\n{'='*50}")
    print(f"  Water Jug Problem")
    print(f"  Jug A capacity : {capacity_a} L")
    print(f"  Jug B capacity : {capacity_b} L")
    print(f"  Target         : {target} L")
    print(f"{'='*50}")

    solution = solve_water_jug(capacity_a, capacity_b, target)

    if solution is None:
        print("  [X] No solution exists for this configuration.")
    else:
        print(f"  [OK] Solution found in {len(solution) - 1} step(s):\n")
        print(f"  {'Step':<6} {'Jug A':>8} {'Jug B':>8}")
        print(f"  {'-'*24}")
        for i, (a, b) in enumerate(solution):
            label = "Start" if i == 0 else f"  {i}"
            print(f"  {label:<6} {a:>6} L  {b:>6} L")
    print()


# ── Example runs ──────────────────────────────────────────────
if __name__ == "__main__":
    # Classic problem: 3L and 5L jugs, measure 4L
    print_solution(capacity_a=3, capacity_b=5, target=4)

    # Another example: 4L and 3L jugs, measure 2L
    print_solution(capacity_a=4, capacity_b=3, target=2)

    # Impossible case
    print_solution(capacity_a=2, capacity_b=4, target=3)

    # Interactive mode
    print("-- Custom Input ------------------------------------------")
    try:
        ca = int(input("Enter capacity of Jug A: "))
        cb = int(input("Enter capacity of Jug B: "))
        t  = int(input("Enter target amount    : "))
        print_solution(ca, cb, t)
    except ValueError:
        print("Invalid input. Please enter integers only.")
