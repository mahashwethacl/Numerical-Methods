
def f(x):
    return x**3 - x - 2


def regula_falsi(a, b, tolerance=0.00001, max_iterations=100):

    if f(a) * f(b) >= 0:
        print("Invalid interval. Choose opposite signs.")
        return None

    print("Iteration\t a\t\t b\t\t c\t\t f(c)")

    for iteration in range(1, max_iterations + 1):

        fa = f(a)
        fb = f(b)

        c = (a * fb - b * fa) / (fb - fa)

        fc = f(c)

        print(
            f"{iteration}\t\t{a:.5f}\t{b:.5f}\t"
            f"{c:.5f}\t{fc:.5f}"
        )

        if abs(fc) < tolerance:
            return c

        if fa * fc < 0:
            b = c
        else:
            a = c

    print("Maximum iterations reached.")
    return c


root = regula_falsi(1, 2)

if root is not None:
    print("\nApproximate Root:", round(root, 5))
