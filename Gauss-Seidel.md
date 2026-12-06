# Gauss-Seidel Iterative Method

## 1. Introduction

The Gauss-Seidel Method is an iterative numerical technique used to solve systems of simultaneous linear equations.

It calculates unknown variables repeatedly using the latest available values from the current iteration.

## 2. Mathematical Principle

Consider the system:

10x + y + z = 12

2x + 10y + z = 13

2x + 2y + 10z = 14

Rearranging:

x = (12 - y - z) / 10

y = (13 - 2x - z) / 10

z = (14 - 2x - 2y) / 10

Unlike the Jacobi Method, newly calculated values are immediately used in the remaining calculations.

## 3. Mathematical Formula

For a system of n linear equations:

xᵢ⁽ᵏ⁺¹⁾ = [bᵢ - Σ(aᵢⱼxⱼ⁽ᵏ⁺¹⁾) - Σ(aᵢⱼxⱼ⁽ᵏ⁾)] / aᵢᵢ

The first summation includes variables already updated in the current iteration, while the second includes variables not yet updated.

## 4. Algorithm

1. Write the system of linear equations.
2. Rearrange each equation to isolate one variable.
3. Choose initial approximations.
4. Calculate the first variable.
5. Use its new value to calculate the second variable.
6. Continue using updated values for the remaining variables.
7. Repeat until the required accuracy is achieved.

## 5. Solved Example

Solve the following system using the Gauss-Seidel Method:

10x + y + z = 12

2x + 10y + z = 13

2x + 2y + 10z = 14

Rearranging:

x = (12 - y - z) / 10

y = (13 - 2x - z) / 10

z = (14 - 2x - 2y) / 10

Initial approximation:

x₀ = 0, y₀ = 0, z₀ = 0

First iteration:

x₁ = (12 - 0 - 0) / 10 = 1.20000

y₁ = (13 - 2(1.2) - 0) / 10 = 1.06000

z₁ = (14 - 2(1.2) - 2(1.06)) / 10 = 0.90800

Second iteration:

x₂ = (12 - 1.06 - 0.908) / 10 = 1.00320

y₂ = (13 - 2(1.0032) - 0.908) / 10 = 1.00856

z₂ = (14 - 2(1.0032) - 2(1.00856)) / 10 = 0.99885

Continue the process until convergence.

Approximate solution:

x = 1.00000

y = 1.00000

z = 1.00000

## 6. Advantages

- Often converges faster than the Jacobi Method.
- Uses newly calculated values immediately.
- Suitable for solving systems of linear equations.
- Simple to implement computationally.

## 7. Limitations

- Convergence is not guaranteed for every system.
- Requires a suitable initial approximation.
- Results may depend on the arrangement of equations.
- Diagonal dominance is a useful sufficient condition for convergence.

## 8. Applications

- Engineering computations.
- Scientific computing.
- Numerical linear algebra.
- Mathematical modelling.
- Systems of simultaneous equations.

## 9. Conclusion

The Gauss-Seidel Method is an important iterative technique for solving systems of linear equations. By using updated values immediately, it can achieve convergence in fewer iterations than the Jacobi Method for suitable systems.