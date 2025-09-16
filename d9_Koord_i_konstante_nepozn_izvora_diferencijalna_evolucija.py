import random
import math

# Parametri problema
DIM = 6  # x1, y1, A1, x2, y2, A2

# Granice promenljivih (x, y u [-15, 15], amplituda u [-100, 100])
bounds = [
    (-15, 15),   # x1
    (-15, 15),   # y1
    (-100, 100), # A1
    (-15, 15),   # x2
    (-15, 15),   # y2
    (-100, 100)  # A2
]

# Koordinate mernih tačaka po obodu kvadrata [-15, 15]
measurement_points = [
    (-15, -15), (-10, -15), (-5, -15), (0, -15), (5, -15), (10, -15), (15, -15),
    (15, -10), (15, -5), (15, 0), (15, 5), (15, 10), (15, 15),
    (10, 15), (5, 15), (0, 15), (-5, 15), (-10, 15), (-15, 15),
    (-15, 10), (-15, 5), (-15, 0), (-15, -5), (-15, -10)
]

# Merene vrednosti S
S_measured = [
 -0.09940112332480822, -0.09570265063923192, -0.07782620994584906,
 -0.044595775065571636, -0.008470411838648773, -0.0013292572938769093,
 -0.01402876134848341, 0.0011785680597112547, -0.0016096599564817682,
 -0.03141072397571561, -0.05773121434057853, -0.07098734083487862,
 -0.07421256224434619, -0.09674779542915338, -0.13216942328836218,
 -0.18406033359301877, -0.24214426775005213, -0.25978279767024376,
 -0.2186443973931424, -0.3289283483195699, -0.4205252223787085,
 -0.32130499477499636, -0.205134242990832, -0.13760381018149595
]

# Funkcija cilja
def objective(x):
    total = 0.0
    for idx, (xi, yi) in enumerate(measurement_points):
        r1 = math.hypot(xi - x[0], yi - x[1])
        r2 = math.hypot(xi - x[3], yi - x[4])
        pred = x[2]/(r1 + 1e-6) + x[5]/(r2 + 1e-6)
        diff = S_measured[idx] - pred
        total += diff**2
    return total

# Diferencijalna evolucija
def differential_evolution(pop_size=50, F=0.8, CR=0.9, max_generations=1000):
    population = []
    for _ in range(pop_size):
        individual = [random.uniform(bounds[i][0], bounds[i][1]) for i in range(DIM)]
        population.append(individual)

    fitness = [objective(ind) for ind in population]

    generation = 0
    while generation < max_generations:
        for i in range(pop_size):
            indices = list(range(pop_size))
            indices.remove(i)
            a, b, c = random.sample(indices, 3)

            xa, xb, xc = population[a], population[b], population[c]

            # Mutacija
            mutant = []
            for j in range(DIM):
                val = xa[j] + F * (xb[j] - xc[j])
                # Granice
                val = max(bounds[j][0], min(bounds[j][1], val))
                mutant.append(val)

            # Ukrštanje (binomijalno)
            trial = []
            R = random.randint(0, DIM-1)
            for j in range(DIM):
                if random.random() < CR or j == R:
                    trial.append(mutant[j])
                else:
                    trial.append(population[i][j])

            # Selekcija
            trial_fit = objective(trial)
            if trial_fit < fitness[i]:
                population[i] = trial
                fitness[i] = trial_fit

        generation += 1

        if generation % 100 == 0:
            print(f"Generacija {generation}, najbolji fitnes: {min(fitness):.6e}")

        if min(fitness) <= 1e-14:
            break

    best_idx = fitness.index(min(fitness))
    return population[best_idx], fitness[best_idx]

# Pokretanje algoritma
solution, final_fit = differential_evolution()

# Ispis rešenja
print("\nPronađeno rešenje:")
labels = ["x1", "y1", "A1", "x2", "y2", "A2"]
for name, val in zip(labels, solution):
    print(f"{name} = {val:.10f}")

x = [solution[0], solution[1], solution[3], solution[4], solution[2], solution[5]]
print("\nx=" + str(x))

print(f"\nFinalni fitnes: {final_fit:.6e}")
