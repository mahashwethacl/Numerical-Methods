# Jacobi Iterative Method

## 1. Introduction

The Jacobi Iterative Method is a numerical technique used to solve a system of simultaneous linear equations.

It is an iterative method in which the values of unknown variables are repeatedly calculated using the values from the previous iteration.

## 2. Mathematical Principle

Consider a system of three linear equations:

a1x + b1y + c1z = d1

a2x + b2y + c2z = d2

a3x + b3y + c3z = d3

Rearranging the equations:

x = (d1 - b1y - c1z) / a1

y = (d2 - a2x - c2z) / b2

z = (d3 - a3x - b3y) / c3

In the Jacobi Method, all new values are calculated using the values from the previous iteration.

## 3. Formula

For a system of n linear equations:

xᵢ⁽ᵏ⁺¹⁾ = [bᵢ - Σ(aᵢⱼxⱼ⁽ᵏ⁾)] / aᵢᵢ

Where the summation excludes j = i.

- k = Current iteration
- k+1 = Next iteration
- x = Unknown variable
- a = Coefficient
- b = Constant term

## 4. Algorithm

1. Write the system of linear equations.
2. Rearrange each equation to isolate one variable.
3. Choose initial approximations for all variables.
4. Calculate new values using only the previous iteration values.
5. Repeat the calculations.
6. Stop when the difference between successive iterations is within the specified tolerance.

## 5. Solved Example

Solve the following system using the Jacobi Iterative Method:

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

y₁ = (13 - 0 - 0) / 10 = 1.30000

z₁ = (14 - 0 - 0) / 10 = 1.40000

Second iteration:

x₂ = (12 - 1.3 - 1.4) / 10 = 0.93000

y₂ = (13 - 2(1.2) - 1.4) / 10 = 0.92000

z₂ = (14 - 2(1.2) - 2(1.3)) / 10 = 0.90000

Continue the process until convergence.

Approximate solution:

x = 1.00000

y = 1.00000

z = 1.00000

## 6. Advantages

- Easy to understand and implement.
- Suitable for large systems of linear equations.
- Simple iterative calculations.
- Can be implemented efficiently using computers.

## 7. Limitations

- Convergence is not guaranteed for every system.
- May require many iterations.
- A suitable initial approximation is important.
- Generally requires diagonal dominance or another suitable convergence condition.

## 8. Applications

- Engineering calculations.
- Scientific computing.
- Numerical linear algebra.
- Mathematical modelling.
- Large systems of equations.

## 9. Conclusion

The Jacobi Iterative Method is an important numerical technique for solving systems of simultaneous linear equations. It uses previous iteration values to calculate new approximations until the required accuracy is achieved.