# Regula Falsi Method (False Position Method)

## 1. Introduction

The Regula Falsi Method, also known as the False Position Method, is an iterative numerical technique used to find approximate roots of nonlinear equations.

It uses a straight line joining two points on the curve to estimate the root of the equation.

## 2. Mathematical Principle

Consider a continuous function:

f(x) = 0

Choose two initial values a and b such that:

f(a) × f(b) < 0

This indicates that at least one root exists between a and b.

The method estimates the root using linear interpolation.

## 3. Mathematical Formula

The approximate root is calculated using:

c = [a × f(b) - b × f(a)] / [f(b) - f(a)]

Where:

- a = Lower endpoint
- b = Upper endpoint
- f(a) = Function value at a
- f(b) = Function value at b
- c = Approximate root

The interval is updated according to the sign of the function values.

If f(a) × f(c) < 0, replace b with c.

Otherwise, replace a with c.

## 4. Algorithm

1. Define the function f(x).
2. Select the initial interval [a, b].
3. Check whether f(a) × f(b) < 0.
4. Calculate the approximate root using the Regula Falsi formula.
5. Evaluate f(c).
6. Update the interval based on the sign.
7. Repeat until the required accuracy is obtained.

## 5. Solved Example

Find the approximate root of:

f(x) = x³ - x - 2

Initial interval:

a = 1, b = 2

Function values:

f(1) = -2

f(2) = 4

Since f(1) × f(2) < 0, a root exists between 1 and 2.

First iteration:

c = [1 × 4 - 2 × (-2)] / [4 - (-2)]

c = 8 / 6

c = 1.33333

Evaluating the function:

f(1.33333) ≈ -0.96296

Since the function value is negative, the new interval becomes [1.33333, 2].

The process is repeated until the required accuracy is reached.

Approximate root = 1.52138

## 6. Advantages

- Does not require differentiation.
- Uses a simple linear interpolation formula.
- Maintains a root-bracketing interval.
- Can converge faster than Bisection in suitable cases.

## 7. Limitations

- Convergence may be slow in some cases.
- One endpoint may remain fixed for many iterations.
- Convergence is not always faster than Bisection.
- Requires an initial interval with opposite signs.

## 8. Applications

- Engineering calculations.
- Scientific computing.
- Nonlinear equation solving.
- Mathematical modelling.
- Numerical analysis.

## 9. Conclusion

The Regula Falsi Method is a numerical root-finding technique based on linear interpolation. It provides a useful alternative to the Bisection Method when solving nonlinear equations.