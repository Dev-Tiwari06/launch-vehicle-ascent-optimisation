"""US Standard Atmosphere 1976 from sea level to 86 km, giving temperature, pressure and density."""

import numpy as np
from constants import G0, M0, R_STAR, R0_GEOPOT

# Geopotential altitude at the base of each of the seven layers in m
H_B = np.array([0.0, 11000.0, 20000.0, 32000.0, 47000.0, 51000.0, 71000.0])

# Top of the model in geopotential altitude in m (the same point as 86 km geometric)
H_TOP = 84852.0

# Temperature lapse rate in each layer in K/m (zero means the layer is isothermal)
L_B = np.array([-0.0065, 0.0, 0.0010, 0.0028, 0.0, -0.0028, -0.0020])

# Temperature at each layer base in K
T_B = np.array([288.15, 216.65, 216.65, 228.65, 270.65, 270.65, 214.65])

# Pressure at each layer base in Pa (published values from the standard)
P_B = np.array([101325.0, 22632.06, 5474.889, 868.0187, 110.9063, 66.93887, 3.956420])

def geopotential(h):
    """Convert geometric altitude h in m to geopotential altitude in m."""
    # Stretches altitude so that gravity can be treated as the constant g0 in the formulas
    return R0_GEOPOT * h / (R0_GEOPOT + h)

def layer_state(h_g, h_b, T_b, L_b, p_b):
    """Temperature, pressure and density at geopotential altitude h_g inside one layer."""
    # Temperature changes linearly with altitude inside the layer
    T_atm = T_b + L_b * (h_g - h_b)

    # The group g0 M0 / R* appears in both pressure formulas, so compute it once
    k = G0 * M0 / R_STAR

    # Swap zero lapse rates for 1 so the gradient formula never divides by zero
    # (that result is thrown away in isothermal layers anyway)
    L_safe = np.where(L_b == 0.0, 1.0, L_b)

    # Gradient layer formula, p = p_b (T_b / T_atm)^(k / L_b)
    p_gradient = p_b * (T_b / T_atm) ** (k / L_safe)

    # Isothermal layer formula, p = p_b exp(-k (h_g - h_b) / T_b)
    p_isothermal = p_b * np.exp(-k * (h_g - h_b) / T_b)

    # Keep whichever formula matches the layer type
    p = np.where(L_b == 0.0, p_isothermal, p_gradient)

    # Ideal gas law gives density from pressure and temperature
    rho = p * M0 / (R_STAR * T_atm)

    return T_atm, p, rho

def atmosphere(h):
    """Temperature, pressure and density at geometric altitude h in m."""
    # The standard's formulas work in geopotential altitude
    h_g = geopotential(np.asarray(h, dtype=float))

    # Hold altitudes above the top of the model at the top, so the formulas stay valid
    h_eval = np.minimum(h_g, H_TOP)

    # Index of the layer each altitude sits in (the last layer base at or below it)
    i = np.clip(np.searchsorted(H_B, h_eval, side="right") - 1, 0, len(H_B) - 1)

    # Evaluate the layer formulas using that layer's base values
    T_atm, p, rho = layer_state(h_eval, H_B[i], T_B[i], L_B[i], P_B[i])

    # Above 86 km the air is thin enough that pressure and density are treated as zero
    above = h_g > H_TOP
    p = np.where(above, 0.0, p)
    rho = np.where(above, 0.0, rho)

    return T_atm, p, rho