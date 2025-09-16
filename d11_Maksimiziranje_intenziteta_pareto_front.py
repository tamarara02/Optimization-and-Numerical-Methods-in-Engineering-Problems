import numpy as np
import matplotlib.pyplot as plt

# Broj iteracija
n_iter = 10**6

# Fizičke konstante
I = 1  # A
delta = 1e-2  # m
sigma = 58e6  # S/m
pi = np.pi

# Granice promenljivih
a_min, a_max = 1e-2, 5e-2
b_min, b_max = 0.1, 0.4
S_min, S_max = 0.5e-6, 3e-6

# Generisanje slučajnih rešenja
a = np.random.uniform(a_min, a_max, n_iter)
b = np.random.uniform(b_min, b_max, n_iter)
S = np.random.uniform(S_min, S_max, n_iter)

# Izračunavanje z0
z0 = b / 2 + delta

# Izračunavanje H
sqrt_pi_over_4S = np.sqrt(np.pi / (4 * S))
term1 = (z0 + b / 2) / np.sqrt(a**2 + (z0 + b / 2)**2)
term2 = (z0 - b / 2) / np.sqrt(a**2 + (z0 - b / 2)**2)
H = 0.5 * I * sqrt_pi_over_4S * (term1 - term2)

# Izračunavanje R
R = (2 * pi * a * b / (sigma * S)) * np.sqrt(pi / (4 * S))

# Pareto front: tražimo sve nerešive tačke (ne postoji drugo rešenje koje je bolje u oba kriterijuma)
def is_pareto_efficient(costs):
    is_efficient = np.ones(costs.shape[0], dtype=bool)
    for i, c in enumerate(costs):
        if is_efficient[i]:
            is_efficient[is_efficient] = np.any(costs[is_efficient] < c, axis=1) | np.all(costs[is_efficient] == c, axis=1)
            is_efficient[i] = True  # tačka je još uvek važeća
    return is_efficient

# Napomena: Maksimizacija H -> -H kako bi radili sa minimizacijom obe funkcije
points = np.column_stack((R, -H))
pareto_mask = is_pareto_efficient(points)

# Crtanje
plt.figure(figsize=(10, 6))
plt.scatter(R, H, s=1, alpha=0.3, label='Sva rešenja')
plt.scatter(R[pareto_mask], H[pareto_mask], color='red', s=3, label='Pareto front')
plt.xlabel('R (Ohm)')
plt.ylabel('H (A/m)')
plt.title('Pareto front optimizacije elektromagneta')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("pareto_front.png", dpi=300)
plt.show()
