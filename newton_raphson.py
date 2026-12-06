
def f(x):
    return x**3 - x - 2


def df(x):
    return 3*x**2 - 1


def newton_raphson(x0, tolerance=0.00001, max_iterations=100):

    print("Iteration\t x\t\t f(x)")

    for iteration in range(1, max_iterations + 1):

        if df(x0) == 0:
            print("Error: Derivative is zero.")
            return None

        x1 = x0 - f(x0) / df(x0)

        print(f"{iteration}\t\t{x1:.5f}\t{f(x1):.5f}")

        if abs(x1 - x0) < tolerance:
            return x1

        x0 = x1

    print("Maximum iterations reached.")
    return x0


initial_guess = 1.5

root = newton_raphson(initial_guess)

if root is not None:
    print("\nApproximate Root:", round(root, 5))
