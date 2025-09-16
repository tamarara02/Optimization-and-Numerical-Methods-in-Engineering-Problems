import random
import math

# Poznate tačke
points_A_B_C = [(1,4,0), (3,2,0), (2,7,1)]
points_D_E_F = [(6,3,3), (7,6,5), (5,7,4)]

# Funkcija cilja: ukupna dužina puta
def objective(x):
    x1, y1, z1, x2, y2, z2 = x
    total = 0.0

    # A, B, C do S1
    for (xi, yi, zi) in points_A_B_C:
        total += math.sqrt((xi - x1)**2 + (yi - y1)**2 + (zi - z1)**2)

    # S1 do S2
    total += math.sqrt((x1 - x2)**2 + (y1 - y2)**2 + (z1 - z2)**2)

    # D, E, F do S2
    for (xi, yi, zi) in points_D_E_F:
        total += math.sqrt((xi - x2)**2 + (yi - y2)**2 + (zi - z2)**2)

    return total

# PSO bez klase
def pso(num_particles=30, max_iter=1000):
    bounds = [(0,10), (0,10), (0,10), (0,10), (0,10), (0,10)]

    w = 0.7  # inercija
    c1 = 1.5 # kognitivni faktor
    c2 = 1.5 # socijalni faktor

    # Inicijalizacija jata
    particles = []
    velocities = []
    personal_best = []
    personal_best_values = []

    for _ in range(num_particles):
        pos = [random.uniform(b[0], b[1]) for b in bounds]
        vel = [0.0 for _ in bounds]
        val = objective(pos)
        particles.append(pos)
        velocities.append(vel)
        personal_best.append(pos[:])
        personal_best_values.append(val)

    # Globalno najbolje
    global_best = personal_best[0][:]
    global_best_value = personal_best_values[0]

    for i in range(num_particles):
        if personal_best_values[i] < global_best_value:
            global_best_value = personal_best_values[i]
            global_best = personal_best[i][:]

    # Glavna petlja
    for iter in range(max_iter):
        for i in range(num_particles):
            for j in range(6):
                r1 = random.random()
                r2 = random.random()

                velocities[i][j] = (w * velocities[i][j] +
                                    c1 * r1 * (personal_best[i][j] - particles[i][j]) +
                                    c2 * r2 * (global_best[j] - particles[i][j]))

                particles[i][j] += velocities[i][j]

                # Ograničavanje
                particles[i][j] = max(bounds[j][0], min(bounds[j][1], particles[i][j]))

            # Evaluacija
            val = objective(particles[i])

            # Lično najbolje
            if val < personal_best_values[i]:
                personal_best_values[i] = val
                personal_best[i] = particles[i][:]

                # Globalno najbolje
                if val < global_best_value:
                    global_best_value = val
                    global_best = particles[i][:]

        # Prikaz napretka
        if iter % 100 == 0 or iter == max_iter-1:
            print(f"Iteracija {iter}, najbolja vrednost: {global_best_value:.6f}")

    return global_best, global_best_value

# Pokreni PSO
resenje, min_duzina = pso()

# Ispis rešenja
print("\nOptimalne koordinate:")
print(f"S1 = ({resenje[0]:.3f}, {resenje[1]:.3f}, {resenje[2]:.3f})")
print(f"S2 = ({resenje[3]:.3f}, {resenje[4]:.3f}, {resenje[5]:.3f})")
print(f"Minimalna dužina puta: {min_duzina:.3f}")
