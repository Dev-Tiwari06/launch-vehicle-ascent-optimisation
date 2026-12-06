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

# Part of Earth's spin normal to the trajectory plane in rad/s, omega_n = omega_E cos(i)
# Negative for a sun-synchronous launch, so Earth's rotation works against the ascent
OMEGA_N = OMEGA_E * np.cos(I_TARGET)
