# 8-Queens problem using backtracking

N = 8  # size of the board (8x8)

def is_safe(board, row, col):
    for r in range(row):
        c = board[r]
        # same column
        if c == col:
            return False
        # same diagonal
        if abs(r - row) == abs(c - col):
            return False
    return True

def solve_queens(row, board, solutions):
    if row == N:
        # one complete solution found
        solutions.append(board.copy())
        return

    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col           # place queen
            solve_queens(row + 1, board, solutions)
            board[row] = -1            # backtrack (optional, for clarity)

def print_board(board):
    for r in range(N):
        line = ["." ] * N
        line[board[r]] = "Q"
        print(" ".join(line))
    print()

if __name__ == "__main__":
    # board[row] = column of queen in that row, -1 = no queen yet
    board = [-1] * N
    solutions = []

    solve_queens(0, board, solutions)

    print(f"Total solutions found: {len(solutions)}\n")

    # print all solutions
    for idx, sol in enumerate(solutions, start=1):
        print(f"Solution {idx}:")
        print_board(sol)
