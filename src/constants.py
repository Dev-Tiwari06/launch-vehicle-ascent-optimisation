"""Physical constants and mission targets shared across the model, all in SI units."""

import numpy as np

# Earth gravitational parameter GM in m^3/s^2
MU = 3.986004418e14

# Earth equatorial radius in m (spherical Earth model)
R_E = 6378137.0

# Earth sidereal rotation rate in rad/s
OMEGA_E = 7.2921159e-5

# Standard gravity used to define specific impulse in m/s^2
G0 = 9.80665

# Sea-level standard atmospheric pressure in Pa
P0 = 101325.0

# Launch Complex 1 latitude on the Mahia Peninsula in rad (south is negative)
LAT_LC1 = np.radians(-39.26)

# Target circular orbit altitude in m
H_TARGET = 500e3

# Sun-synchronous inclination for a 500 km orbit in rad
I_TARGET = np.radians(97.4)

# Earth's spin rate about the k axis (out of the page) in rad/s, counterclockwise positive
# Positive for a sun-synchronous launch, so the air moves against the downrange direction
OMEGA = -OMEGA_E * np.cos(I_TARGET)

# Molar mass of air (US Standard Atmosphere 1976) in kg/mol
M0 = 0.0289644

# Universal gas constant (US Standard Atmosphere 1976 value) in J/(mol K)
R_STAR = 8.31432

# Earth radius used by the standard to convert to geopotential altitude in m
R0_GEOPOT = 6356766.0