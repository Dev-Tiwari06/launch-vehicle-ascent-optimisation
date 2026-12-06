# Robust Ascent Trajectory Design for a Small Launch Vehicle

## The main question:
**How much payload should a small launch vehicle give up so that it reaches its target orbit reliably, given realistic uncertainty in engine performance, mass and atmosphere?**

An Electron-class two-stage launcher with a kick stage, flying from Launch Complex 1 on the Mahia Peninsula to a 500 km sun-synchronous orbit. A planar ascent simulator, a payload-maximising trajectory optimiser and Monte Carlo dispersion analysis are combined into a robust optimisation that trades payload against the probability of a successful orbit insertion.

> **Status:** work in progress. Phase 1 (simulator) is under way.

## Headline results
To come. The main deliverable is a **Pareto front of payload mass against insertion success probability**, with the payload-maximising design marked on it.

## Method
1. **Simulator.** Planar point-mass ascent in an Earth-centred inertial frame, with altitude-dependent thrust, drag from the US Standard Atmosphere 1976, a co-rotating atmosphere, staging, fairing and battery jettison events, and a kick-stage circularisation burn at apogee. The full derivation of the equations of motion is in [`docs/formulation_notes.pdf`](docs/formulation_notes.pdf).
2. **Nominal optimisation.** Pitch kick, gravity turn and linear tangent steering parameters chosen to maximise payload, subject to the target orbit and a maximum dynamic pressure (SciPy SLSQP with multiple starts).
3. **Monte Carlo dispersion.** Uncertainty in thrust, specific impulse, dry mass, propellant loading, drag coefficient and air density applied to the nominal design.
4. **Robust optimisation.** Sample average approximation with a quantile constraint on the kick-stage propellant margin, swept to trace the Pareto front. Every design is validated on a fresh out-of-sample set of runs.
5. **Validation.** Rocket equation and Kepler orbit checks, integrator convergence, and comparison with altitude and speed read from Rocket Lab launch webcasts.

## Vehicle data
Published Rocket Lab figures for lift-off mass, stage thrust, specific impulse and payload capacity. Values that are not published, such as stage dry masses, are calibrated so the model reproduces the published payload. Every assumption will be listed here once fixed.

## Repo structure
```
docs/        formulation notes (derivation of the equations of motion)
src/         simulator, guidance, orbit, optimisation and Monte Carlo modules
notebooks/   one notebook per phase, added as the project progresses
results/     figures and output tables
```

## How to run
Python 3.14.

```bash
pip install -r requirements.txt
```

Notebooks to follow.

## Author
Dev Tiwari, Engineering Science, University of Auckland

*Independent student project, not affiliated with or endorsed by Rocket Lab.*
