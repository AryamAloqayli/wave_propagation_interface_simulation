import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


# 1) PARAMETERS
L = 1.0                    # Length of domain
Nx = 400                   # Number of spatial grid points
dx = L / (Nx - 1)          # Spatial step size

T_total = 0.8              # Total simulation time
c1 = 1.0                   # Wave speed in left region
c2 = 0.5                   # Wave speed in right region

# Spatial grid
x = np.linspace(0, L, Nx)


# 2) INTERFACE

# Left side has speed c1, right side has speed c2
c = np.where(x < 0.5, c1, c2)


# 3) STABILITY CONDITION

dt = 0.5 * dx / np.max(c)   # Safer time step
Nt = int(T_total / dt)

print(f"dx = {dx:.6f}")
print(f"dt = {dt:.6f}")
print(f"Nt = {Nt}")


# 4) INITIAL CONDITION: Gaussian pulse

x0 = 0.2                    # Initial pulse center
sigma = 0.03                # Pulse width
A = 1.0                     # Amplitude

u0 = A * np.exp(-((x - x0)**2) / (2 * sigma**2))


# 5) INITIAL VELOCITY FOR RIGHT-MOVING PULSE

v0 = c1 * (x - x0) / (sigma**2) * u0

# 6) ARRAYS FOR TIME STEPPING

u_prev = np.zeros(Nx)   # u at previous time step
u_curr = np.zeros(Nx)   # u at current time step
u_next = np.zeros(Nx)   # u at next time step

# Initial displacement
u_curr[:] = u0

# Back-step approximation
u_prev[:] = u0 - dt * v0


# 7) STORAGE FOR ANIMATION

frames = []
save_every = max(1, Nt // 300)


# 8) TIME EVOLUTION

for n in range(Nt):
    # Update interior points
    for i in range(1, Nx - 1):
        u_xx = (u_curr[i + 1] - 2 * u_curr[i] + u_curr[i - 1]) / dx**2

        u_next[i] = (
            2 * u_curr[i]
            - u_prev[i]
            + (dt**2) * (c[i]**2) * u_xx
        )

    
    # Absorbing / outgoing-wave boundary conditions
    # These reduce artificial reflection at the domain edges
    r_left = c1 * dt / dx
    r_right = c2 * dt / dx

    u_next[0] = u_curr[0] - r_left * (u_curr[0] - u_curr[1])
    u_next[-1] = u_curr[-1] - r_right * (u_curr[-1] - u_curr[-2])

    # Save frames for animation
    if n % save_every == 0:
        frames.append(u_curr.copy())

    # Shift time levels
    u_prev, u_curr, u_next = u_curr, u_next, u_prev

print("Number of saved frames:", len(frames))


# 9) STATIC PLOT: FINAL STATE

plt.figure(figsize=(10, 5))
plt.plot(x, u_curr, label="Final Wave")
plt.axvline(0.5, linestyle='--', label='Interface')
plt.xlabel("x")
plt.ylabel("u(x,t)")
plt.title("Wave propagation in inhomogeneous medium")
plt.legend()
plt.grid(True)
plt.savefig("final_wave.png", dpi=300, bbox_inches="tight")
plt.show()


# 10) STATIC PLOT: INTERMEDIATE SNAPSHOT
mid = len(frames) // 2

plt.figure(figsize=(10, 5))
plt.plot(x, frames[mid], label="Intermediate Wave")
plt.axvline(0.5, linestyle='--', label='Interface')
plt.xlabel("x")
plt.ylabel("u(x,t)")
plt.title("Wave at an intermediate time")
plt.legend()
plt.grid(True)
plt.savefig("intermediate_wave.png", dpi=300, bbox_inches="tight")
plt.show()


# 11) ANIMATION
fig, ax = plt.subplots(figsize=(10, 5))
line, = ax.plot([], [], lw=2)
ax.axvline(0.5, linestyle='--', label='Interface')

ax.set_xlim(0, L)
ax.set_ylim(-1.2, 1.2)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
ax.set_title("Wave propagation animation")
ax.grid(True)
ax.legend()

def init():
    line.set_data([], [])
    return line,

def update(frame):
    line.set_data(x, frames[frame])
    ax.set_title(f"Wave propagation animation | frame {frame+1}/{len(frames)}")
    return line,

ani = FuncAnimation(
    fig,
    update,
    frames=len(frames),
    init_func=init,
    interval=35,
    blit=False,
    repeat=True
)

ani.save("wave_animation.gif", writer="pillow", fps=20)

plt.show()