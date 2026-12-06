
def f(x):
    return x**3 - x - 2


def bisection(a, b, tolerance=0.00001):
    if f(a) * f(b) >= 0:
        print("Invalid interval. Choose values with opposite signs.")
        return None

    iteration = 1

    print("Iteration\t a\t\t b\t\t c\t\t f(c)")

    while (b - a) / 2 > tolerance:
        c = (a + b) / 2

        print(
            f"{iteration}\t\t{a:.5f}\t{b:.5f}\t"
            f"{c:.5f}\t{f(c):.5f}"
        )

        if f(c) == 0:
            return c

        elif f(a) * f(c) < 0:
            b = c

        else:
            a = c

        iteration += 1

    return (a + b) / 2


root = bisection(1, 2)

print("\nApproximate Root:", round(root, 5))

