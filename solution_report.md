# Assignment Solution Report

## Result

**θ = 30°**

**M = 0.03**

**X = 55**

## Approach

The supplied parametric equation can be represented as a rotation and translation of
`t` and `exp(M|t|) sin(0.3t)`. For each candidate θ and X, the observed points are
inverse-rotated around `(X, 42)` to obtain coordinates `(u, v)`, where the model
requires `u=t` and `v=exp(M|t|)sin(0.3t)`.

The parameters were estimated by minimizing the L1 residual between the observed
rotated `v` coordinate and the model value. Differential Evolution was used for
bounded global search and Least Squares for refinement.

The refined numerical solution was:

- θ = 29.9999729322°
- M = 0.0299999969
- X = 54.9999982128

These are effectively the clean values θ=30°, M=0.03, X=55.

## Verification

The inferred t values range from 6.04940547 to 59.99517070, within
the required interval 6 < t < 60.

The refined L1 residual is 0.00383970815789, with RMSE 3.48616115132e-06.

See `fit_plot.png` for the visual comparison.
