from collections import deque

def water_jug_bfs(jug1, jug2, target):
    # To store visited states
    visited = set()
    # Queue for BFS: stores (jug1_current, jug2_current)
    queue = deque([(0, 0)])

    while queue:
        a, b = queue.popleft()

        # If target reached
        if a == target or b == target:
            print("Goal reached!")
            print("Final State: (Jug1 =", a, ", Jug2 =", b, ")")
            return

        # avoid revisiting the same state
        if (a, b) in visited:
            continue
        visited.add((a, b))

        print("Current State:", (a, b))

        # Possible operations:
        states = set()

        # 1. Fill jug1
        states.add((jug1, b))
        # 2. Fill jug2
        states.add((a, jug2))
        # 3. Empty jug1
        states.add((0, b))
        # 4. Empty jug2
        states.add((a, 0))
        # 5. Pour jug1 → jug2
        pour = min(a, jug2 - b)
        states.add((a - pour, b + pour))
        # 6. Pour jug2 → jug1
        pour = min(b, jug1 - a)
        states.add((a + pour, b - pour))

        # Add valid states to queue
        for state in states:
            if state not in visited:
                queue.append(state)

    print("No solution exists!")


# Example call
water_jug_bfs(4, 3, 2)
