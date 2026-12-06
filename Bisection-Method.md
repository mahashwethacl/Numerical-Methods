# Bisection Method

## 1. Introduction

The Bisection Method is a numerical technique used to find the approximate root of a nonlinear equation.

It is based on the Intermediate Value Theorem and repeatedly divides an interval into two equal parts.

## 2. Mathematical Principle

Consider a continuous function:

f(x) = 0

If f(a) and f(b) have opposite signs, then at least one root exists between a and b.

Condition:

f(a) × f(b) < 0

## 3. Formula

Midpoint:

c = (a + b) / 2

If f(a) × f(c) < 0, then the root lies between a and c.

Otherwise, the root lies between c and b.

The process is repeated until the required accuracy is achieved.

## 4. Algorithm

1. Define the function f(x).
2. Choose the initial interval [a, b].
3. Check whether f(a) × f(b) < 0.
4. Calculate the midpoint c = (a + b) / 2.
5. Evaluate f(c).
6. Select the new interval based on the sign.
7. Repeat until the required tolerance is reached.

## 5. Solved Example

Find the root of:

f(x) = x³ - x - 2

Initial interval: [1, 2]

f(1) = -2

f(2) = 4

Since f(1) × f(2) < 0, a root exists in [1, 2].

First iteration:

c = (1 + 2) / 2 = 1.5

f(1.5) = -0.125

The new interval is [1.5, 2].

Continue the same process until the desired accuracy is reached.

Approximate root: 1.52138

## 6. Advantages

- Simple and easy to understand.
- Guaranteed convergence when the initial interval brackets a root and the function is continuous.
- Does not require differentiation.

## 7. Limitations

- Convergence is relatively slow.
- Requires an initial interval with opposite signs at the endpoints.
- Cannot directly identify roots where the function does not change sign.

## 8. Applications

- Engineering calculations.
- Scientific computing.
- Numerical equation solving.
- Mathematical modelling.

## 9. Conclusion