# Newton-Raphson Method

## 1. Introduction

The Newton-Raphson Method is an iterative numerical technique used to find approximate roots of nonlinear equations.

It uses the function and its first derivative to obtain successively better approximations to a root.

## 2. Mathematical Principle

Consider a nonlinear equation:

f(x) = 0

Starting with an initial approximation x₀, the next approximation is calculated using the tangent to the curve at the current point.

## 3. Mathematical Formula

xₙ₊₁ = xₙ - f(xₙ) / f'(xₙ)

Where:

- xₙ = Current approximation
- xₙ₊₁ = Next approximation
- f(xₙ) = Function value
- f'(xₙ) = First derivative

The process continues until the required accuracy is achieved.

## 4. Algorithm

1. Define the function f(x).
2. Calculate its first derivative f'(x).
3. Choose an initial approximation x₀.
4. Calculate the next approximation using the Newton-Raphson formula.
5. Check whether the difference between successive approximations is within the required tolerance.
6. Repeat until convergence or the maximum number of iterations is reached.

## 5. Solved Example

Find the approximate root of:

f(x) = x³ - x - 2

First derivative:

f'(x) = 3x² - 1

Initial approximation:

x₀ = 1.5

Using the formula:

xₙ₊₁ = xₙ - f(xₙ) / f'(xₙ)

First iteration:

f(1.5) = -0.125

f'(1.5) = 5.75

x₁ = 1.5 - (-0.125 / 5.75)

x₁ = 1.52174

Second iteration:

x₂ ≈ 1.52138

Third iteration:

x₃ ≈ 1.52138

The approximations converge towards the root.

## 6. Iteration Table

| Iteration | Approximation |
|---|---:|
| 0 | 1.50000 |
| 1 | 1.52174 |
| 2 | 1.52138 |
| 3 | 1.52138 |

Approximate root = 1.52138

## 7. Advantages

- Usually converges faster than the Bisection Method near a suitable root.
- Requires fewer iterations in many practical problems.
- Useful for solving nonlinear equations.

## 8. Limitations

- Requires the first derivative of the function.
- The derivative must not be zero at the iteration point.
- A poor initial approximation may cause divergence.
- Convergence is not guaranteed for every initial value.

## 9. Applications

- Engineering computations.
- Scientific research.
- Mathematical modelling.
- Nonlinear equation solving.
- Optimization problems.

## 10. Conclusion

The Newton-Raphson Method is an efficient iterative technique for finding approximate roots of nonlinear equations. Its convergence can be rapid when a suitable initial approximation is selected.