import itertools

def travelling_salesman(distance_matrix, start=0):
    num_cities = len(distance_matrix)
    cities = list(range(num_cities))

    # cities except the starting one
    cities.remove(start)

    min_cost = float('inf')
    best_path = None

    # Check all permutations of remaining cities
    for perm in itertools.permutations(cities):
        path = (start,) + perm + (start,)

        # Calculate cost of the path
        cost = 0
        for i in range(len(path) - 1):
            cost += distance_matrix[path[i]][path[i+1]]

        # Update minimum
        if cost < min_cost:
            min_cost = cost
            best_path = path

    return best_path, min_cost


# Example distance matrix (complete graph)
distance_matrix = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

best_route, best_cost = travelling_salesman(distance_matrix)

print("Best Route:", best_route)
print("Minimum Cost:", best_cost)
