import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution, least_squares

DATA_FILE = "xy_data.csv"

# Assignment model:
# x = t*cos(theta) - exp(M*|t|)*sin(0.3*t)*sin(theta) + X
# y = 42 + t*sin(theta) + exp(M*|t|)*sin(0.3*t)*cos(theta)

df = pd.read_csv(DATA_FILE)
x = df["x"].to_numpy(dtype=float)
y = df["y"].to_numpy(dtype=float)

def residual(params):
    theta_deg, M, X = params
    theta = np.deg2rad(theta_deg)

    # Inverse rotation:
    # u = t
    # v = exp(M*|t|) * sin(0.3*t)
    u = (x - X)*np.cos(theta) + (y - 42.0)*np.sin(theta)
    v = -(x - X)*np.sin(theta) + (y - 42.0)*np.cos(theta)

    return v - np.exp(M*np.abs(u))*np.sin(0.3*u)

def objective(params):
    r = residual(params)
    theta_deg, M, X = params
    theta = np.deg2rad(theta_deg)
    u = (x - X)*np.cos(theta) + (y - 42.0)*np.sin(theta)

    # Soft penalty if inferred t values leave 6 < t < 60.
    penalty = 100.0 * np.sum(
        np.maximum(6.0-u, 0.0)**2 + np.maximum(u-60.0, 0.0)**2
    )
    return np.sum(np.abs(r)) + penalty

bounds = [
    (0.0, 50.0),       # theta in degrees
    (-0.05, 0.05),     # M
    (0.0, 100.0)       # X
]

# Global search, followed by local refinement.
global_fit = differential_evolution(
    objective, bounds=bounds, seed=42, tol=1e-10, popsize=20, polish=True
)

fit = least_squares(
    residual,
    global_fit.x,
    bounds=([0.0, -0.05, 0.0], [50.0, 0.05, 100.0]),
    xtol=1e-14,
    ftol=1e-14,
    gtol=1e-14,
    max_nfev=100000
)

theta, M, X = fit.x
r = residual(fit.x)

print("Estimated parameters")
print(f"theta = {theta:.10f} degrees")
print(f"M     = {M:.10f}")
print(f"X     = {X:.10f}")
print()
print("Rounded submission values")
print(f"theta = {theta:.6f} degrees")
print(f"M     = {M:.8f}")
print(f"X     = {X:.6f}")
print()
print("Fit statistics")
print(f"L1 residual (rotated normal coordinate) = {np.sum(np.abs(r)):.12g}")
print(f"MAE                                  = {np.mean(np.abs(r)):.12g}")
print(f"RMSE                                 = {np.sqrt(np.mean(r*r)):.12g}")
print(f"Maximum absolute residual            = {np.max(np.abs(r)):.12g}")

# The fitted values are effectively:
# theta = 30 degrees, M = 0.03, X = 55.
