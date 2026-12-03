import numpy as np, torch
from python_vehicle_simulator.vehicles import otter
from python_vehicle_simulator.lib.gnc import attitudeEuler
print("PyTorch:", torch.__version__)
v = otter()
dt = 0.02
eta, nu, n = np.zeros(6), np.zeros(6), np.zeros(2)
cmd = np.array([0.5, 0.5]) * v.n_max
for k in range(int(30 / dt)):
    nu, n = v.dynamics(eta, nu, n, cmd, dt)
    eta = attitudeEuler(eta, nu, dt)
print(f"30 s sonra: x = {eta[0]:.1f} m, hız = {nu[0]:.3f} m/s")
