
def jacobi(A, b, x, tolerance=0.00001, max_iterations=100):

    n = len(b)

    print("Iteration\t x\t\t y\t\t z")

    for iteration in range(1, max_iterations + 1):

        new_x = [0.0] * n

        for i in range(n):
            total = b[i]

            for j in range(n):
                if i != j:
                    total -= A[i][j] * x[j]

            if A[i][i] == 0:
                print("Error: Zero diagonal element.")
                return None

            new_x[i] = total / A[i][i]

        print(
            f"{iteration}\t\t"
            + "\t".join(f"{value:.5f}" for value in new_x)
        )

        error = max(abs(new_x[i] - x[i]) for i in range(n))

        if error < tolerance:
            return new_x

        x = new_x.copy()

    print("Maximum iterations reached.")
    return x


A = [
    [10, 1, 1],
    [2, 10, 1],
    [2, 2, 10]
]

b = [12, 13, 14]

initial_guess = [0, 0, 0]

solution = jacobi(A, b, initial_guess)

if solution is not None:
    print("\nFinal Solution:")

    for i, value in enumerate(solution):
        print(f"x{i+1} = {value:.5f}")
