# UVCE / FLAM — SDE (R&D Intern) Assignment

## Final answer

The estimated unknown parameters are:

| Parameter | Estimated value | Clean rounded value |
|---|---:|---:|
| θ | 29.9999729322° | **30°** |
| M | 0.0299999969 | **0.03** |
| X | 54.9999982128 | **55** |

For submission, use:

**θ = 30°, M = 0.03, X = 55**

The optimizer result is within numerical precision of these clean values.

## Given parametric curve

For `6 < t < 60`:

```text
x(t) = t*cos(θ) - exp(M*|t|)*sin(0.3t)*sin(θ) + X

y(t) = 42 + t*sin(θ) + exp(M*|t|)*sin(0.3t)*cos(θ)
```

The assignment gives the parameter bounds:

- `0 < θ < 50°`
- `-0.05 < M < 0.05`
- `0 < X < 100`
- `6 < t < 60`

## Data

`xy_data.csv` contains 1,500 `(x, y)` points supplied with the assignment.

## Method

The curve can be viewed as a rotation of the simpler coordinate pair

```text
u = t
v = exp(M*|t|) * sin(0.3t)
```

For a candidate `(θ, M, X)`, rotate each observed point back:

```text
u = (x-X)cos(θ) + (y-42)sin(θ)

v = -(x-X)sin(θ) + (y-42)cos(θ)
```

For a correct set of parameters,

```text
v = exp(M*|u|) * sin(0.3u)
```

Therefore the residual for each data point is

```text
r = v - exp(M*|u|) * sin(0.3u)
```

I minimized the sum of absolute residuals (L1 objective), while enforcing the assignment bounds and penalizing inferred `t` values outside `6 < t < 60`.

The optimization uses:

1. Differential Evolution for a bounded global search.
2. Least Squares for numerical refinement.

This gives:

```text
θ = 29.9999729322°
M = 0.0299999969
X = 54.9999982128
```

which rounds to:

```text
θ = 30°
M = 0.03
X = 55
```

## Fit statistics

Using the refined numerical parameters:

- Number of data points: **1500**
- L1 residual in the rotated normal coordinate: **0.00383970815789**
- Mean absolute residual: **2.55980543859e-06**
- RMSE: **3.48616115132e-06**
- Maximum absolute residual: **1.76150548568e-05**
- Inferred `t` range: **6.04940547 to 59.99517070**

The inferred `t` values stay within the assignment range.

## Files

- `xy_data.csv` — supplied input data
- `solve.py` — parameter estimation code
- `fit_plot.png` — supplied points and fitted curve
- `fitted_parameters.txt` — final numerical result
- `README.md` — explanation and reproducibility instructions
- `requirements.txt` — Python dependencies

## How to run

Install dependencies:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python solve.py
```

The program prints the estimated values and fit statistics.

## Final submission

The required unknown variables are:

```text
θ = 30°
M = 0.03
X = 55
```

The assignment also states that additional code/mathematics used to estimate or extract the variables is a plus, so the solver and explanation are included here.
