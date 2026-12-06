
def lagrange_interpolation(x_values, y_values, x):

    n = len(x_values)

    if n != len(y_values):
        raise ValueError("Both lists must have equal length.")

    if len(set(x_values)) != n:
        raise ValueError("X values must be distinct.")

    result = 0.0

    for i in range(n):

        term = y_values[i]

        for j in range(n):

            if i != j:
                term *= (x - x_values[j]) / (
                    x_values[i] - x_values[j]
                )

        result += term

    return result


# Given data points
x_values = [1, 2, 3]
y_values = [1, 4, 9]

# Interpolation point
x = 2.5

result = lagrange_interpolation(x_values, y_values, x)

print("Given X values:", x_values)
print("Given Y values:", y_values)
print("Interpolation point:", x)

print("\nInterpolated Value:", round(result, 5))
