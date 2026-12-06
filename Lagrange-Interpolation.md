# Lagrange Interpolation Method

## 1. Introduction

Lagrange Interpolation is a numerical technique used to estimate unknown values of a function from a given set of data points.

It constructs an interpolation polynomial that passes through all the given data points.

## 2. Mathematical Principle

Consider a set of n+1 distinct data points:

(x0, y0), (x1, y1), ..., (xn, yn)

The interpolation polynomial is constructed so that it passes through every given point.

## 3. Mathematical Formula

The Lagrange interpolation polynomial is:

P(x) = Σ [yi × Li(x)]

Where:

Li(x) = Product of [(x - xj) / (xi - xj)]

for all j not equal to i.

Here:

- xi = Given x-coordinate
- yi = Corresponding y-coordinate
- Li(x) = Lagrange basis polynomial
- P(x) = Interpolating polynomial

## 4. Algorithm

1. Enter the given data points.
2. Select the value of x at which interpolation is required.
3. Initialize the interpolation result to zero.
4. Calculate each Lagrange basis polynomial.
5. Multiply each basis polynomial by its corresponding y-value.
6. Add all the terms.
7. Display the interpolated value.

## 5. Solved Example

Given the following data:

| x | y |
|---|---|
| 1 | 1 |
| 2 | 4 |
| 3 | 9 |

Find the value of y when x = 2.5.

Using Lagrange interpolation:

P(x) = y0L0(x) + y1L1(x) + y2L2(x)

L0(x) = [(x - 2)(x - 3)] / [(1 - 2)(1 - 3)]

L1(x) = [(x - 1)(x - 3)] / [(2 - 1)(2 - 3)]

L2(x) = [(x - 1)(x - 2)] / [(3 - 1)(3 - 2)]

Substituting x = 2.5:

L0(2.5) = 0.125

L1(2.5) = 0.75

L2(2.5) = 0.125

Therefore:

P(2.5) = 1(0.125) + 4(0.75) + 9(0.125)

P(2.5) = 0.125 + 3 + 1.125

P(2.5) = 4.25

Interpolated value = 4.25

## 6. Advantages

- Simple mathematical formulation.
- Passes through all given data points.
- Does not require equally spaced data.
- Useful for estimating unknown values.

## 7. Limitations

- Higher-degree polynomials can oscillate significantly.
- Adding new data points generally requires recalculating the polynomial.
- Accuracy depends on the quality and distribution of the given data.

## 8. Applications

- Scientific data analysis.
- Engineering calculations.
- Numerical approximation.
- Experimental data interpretation.
- Mathematical modelling.

## 9. Conclusion

Lagrange Interpolation is an important numerical technique used to estimate unknown values from known data points. It constructs a polynomial that passes through all the given observations.