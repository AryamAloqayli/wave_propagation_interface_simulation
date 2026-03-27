# Wave Propagation Interface Simulation

Simulation of 1D wave propagation across an interface with different wave speeds, demonstrating reflection and transmission using finite difference methods.



## Overview

This project simulates the behavior of a wave as it propagates through a medium with a discontinuity in wave speed. A Gaussian pulse is initialized in the left region and travels toward an interface separating two materials.

When the wave reaches the interface, it splits into:

-a transmitted wave that continues into the second medium
-a reflected wave that travels back in the opposite direction

The simulation is implemented in Python using a numerical solution to the 1D wave equation.


## Physics Background

The system is governed by the 1D wave equation:

u_tt = c(x)^2 u_xx

where:

u(x,t) is the wave displacement
c(x) is the wave speed

In this simulation:

-the left region has wave speed c1
-the right region has wave speed c2

At the interface, the change in wave speed causes partial reflection and transmission.

For the chosen parameters ( c1 > c2 ), the reflected wave undergoes phase inversion, meaning it becomes negative.


## Numerical Method

The wave equation is solved using an explicit finite difference method:

-second-order accurate in time
-second-order accurate in space

The update equation is:

u_i^{n+1} = 2u_i^n - u_i^{n-1} + (c_i dt / dx)^2 (u_{i+1}^n - 2u_i^n + u_{i-1}^n)

### Steps:

1. Discretize space into grid points
2. Define wave speed across the domain
3. Initialize a Gaussian pulse
4. Approximate initial velocity for a right-moving wave
5. Time-step the solution using finite differences
6. Apply absorbing boundary conditions
7. Store frames for visualization


## Simulation Setup

- Domain length: L = 1
- Spatial points: Nx = 400
- Time step: chosen using stability condition
- Interface location: x = 0.5
- Wave speeds:

  -Left: c1 = 1.0
  -Right: c2 = 0.5

Initial condition:

- Gaussian pulse centered at x = 0.2
- Right-moving velocity profile


## Results

### Intermediate State (during interaction)

This snapshot shows:

- incident wave approaching interface
- reflected wave (negative)
- transmitted wave

intermediate_wave.png


### Final State

At later times:

- the transmitted wave continues to the right
- the reflected wave exits the domain due to absorbing boundaries

final_wave.png


## Animation

The animation shows the full time evolution:

- wave propagation
- interaction with interface
- reflection and transmission

wave_animation.gif






## What I Learned

- Translating a physical system into a differential equation
- Solving PDEs numerically using finite difference methods
- Understanding wave reflection and transmission
- Implementing absorbing boundary conditions
- Visualizing dynamic systems in Python


## Future Improvements

- Compute reflection and transmission coefficients numerically
- Compare simulation with analytical predictions
- Implement more advanced absorbing boundary conditions
- Extend to 2D wave simulations
- Explore different initial waveforms



## Repository Structure

- `wave_simulation.py` → main simulation code
- `intermediate_wave.png` → snapshot during interaction
- `final_wave.png` → final wave state
- `wave_animation.gif` → animation of propagation

