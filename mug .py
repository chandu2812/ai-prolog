from collections import deque
def water_jug(x_cap, y_cap, target):
    visited = set()
    queue = deque()
    queue.append((0, 0))
    visited.add((0, 0))
    while queue:
        x, y = queue.popleft()
        print(f"State: ({x}, {y})")
        if x == target or y == target:
            print("\nGoal reached!")
            return
        possible_states = []
        # Fill jug X
        possible_states.append((x_cap, y))
        # Fill jug Y
        possible_states.append((x, y_cap))
        # Empty jug X
        possible_states.append((0, y))
        # Empty jug Y
        possible_states.append((x, 0))
        # Pour X → Y
        transfer = min(x, y_cap - y)
        possible_states.append((x - transfer, y + transfer))
        # Pour Y → X
        transfer = min(y, x_cap - x)
        possible_states.append((x + transfer, y - transfer))
        for state in possible_states:
            if state not in visited:
                visited.add(state)
                queue.append(state)

    print("No solution.")
water_jug(4, 3, 2)
