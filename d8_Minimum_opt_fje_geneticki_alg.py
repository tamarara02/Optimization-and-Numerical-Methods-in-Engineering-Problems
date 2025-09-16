import random
import matplotlib.pyplot as plt
import numpy as np

# Podaci o procesima i jezgrima
process_times = [227, 316, 797, 676, 391, 332, 598, 186, 672, 941, 248,
                 948, 667, 95, 441, 886, 697, 326, 733, 220, 81, 159, 340,
                 465, 266, 815, 193, 129, 91, 598, 854, 601, 931, 724,
                 860, 929, 546, 937, 494, 273, 451, 665, 330, 903, 257,
                 339, 258, 355, 5, 628, 282, 68, 616, 176, 304, 440, 150,
                 217, 474, 476, 255, 297, 279, 260, 482, 211, 495, 246,
                 838, 180, 862, 178, 750, 611, 209, 759, 249, 85, 618,
                 536, 634, 174, 248, 684, 80, 875, 428, 618, 313, 178, 9,
                 210, 870, 972, 441, 378, 275, 966, 58, 408]
num_cores = 4

# Parametri genetičkog algoritma
population_size = 2000
generations = 50
mutation_rate = 0.1


# Funkcija za ocenu hromozoma (optimizacija: minimiziranje maksimalnog vremena)
def fitness_function(chromosome):
    core_loads = [0] * num_cores
    for process, core in zip(process_times, chromosome):
        core_loads[core - 1] += process  # Jezgra su sada 1-4
    return max(core_loads)


# Generisanje početne populacije (heuristički balansirana)
def generate_population():
    population = []
    for _ in range(population_size):
        chromosome = []
        core_loads = [0] * num_cores
        for process in process_times:
            core = min(range(1, num_cores + 1), key=lambda c: core_loads[c - 1])
            if random.random() < 0.3:  # Dodaj malo nasumičnosti
                core = random.randint(1, num_cores)
            core_loads[core - 1] += process
            chromosome.append(core)
        population.append(chromosome)
    return population


# Selekcija: turnirska selekcija
def select_parents(population, fitnesses):
    def tournament():
        competitors = random.sample(list(zip(population, fitnesses)), k=5)
        return min(competitors, key=lambda x: x[1])[0]

    return tournament(), tournament()


# Ukrštanje: dvo-pointno
def crossover(parent1, parent2):
    point1, point2 = sorted(random.sample(range(len(process_times)), k=2))
    offspring = parent1[:point1] + parent2[point1:point2] + parent1[point2:]
    return offspring


# Mutacija: promena jezgra za proces
def mutate(chromosome):
    if random.random() < mutation_rate:
        index = random.randint(0, len(chromosome) - 1)
        chromosome[index] = random.randint(1, num_cores)
    return chromosome


# Glavna funkcija za jedno pokretanje genetičkog algoritma
def genetic_algorithm_run():
    population = generate_population()
    fitness_history = []  # Čuvanje fitness vrednosti za svaku generaciju
    best_solution = None
    best_fitness = float('inf')
    all_fitnesses = []

    for generation in range(generations):
        fitnesses = [fitness_function(chromosome) for chromosome in population]
        best_generation_fitness = min(fitnesses)  # Najbolja fitness vrednost u generaciji
        fitness_history.append(best_generation_fitness)  # Čuvanje samo najbolje fitness vrednosti

        # Append these 10 smallest values to the all_fitnesses list

        """
        f = sorted(fitnesses)
        if generation>30:
            for s in range(5):
                all_fitnesses.append(f[s])
        """
        for f in fitnesses:
            all_fitnesses.append(f)

        # Pronalaženje najboljeg rešenja u ovoj generaciji
        if best_generation_fitness < best_fitness:
            best_fitness = best_generation_fitness
            best_solution = population[fitnesses.index(best_fitness)]

        # Generacija nove populacije
        new_population = []
        for _ in range(population_size // 2):
            parent1, parent2 = select_parents(population, fitnesses)
            offspring1 = mutate(crossover(parent1, parent2))
            offspring2 = mutate(crossover(parent2, parent1))
            new_population.extend([offspring1, offspring2])

        # Elitizam: čuvanje najboljeg
        new_population.append(best_solution)
        population = new_population

    return all_fitnesses, fitness_history, best_solution, best_fitness


# Pokretanje algoritma 20 puta
all_fitness_histories = []
all_best_solutions = []
allf = []

best_global_fitness = float('inf')  # Globalni najbolji fitness
best_global_solution = None  # Globalno najbolje rešenje

for run in range(1, 21):
    toall, fitness_history, best_solution, best_fitness = genetic_algorithm_run()
    toall = sorted(toall, reverse=True)
    allf.append(toall)
    all_fitness_histories.append(fitness_history)
    all_best_solutions.append((best_solution, best_fitness))

    if best_fitness < best_global_fitness:
        best_global_fitness = best_fitness
        best_global_solution = best_solution

    # Štampanje najboljeg rešenja za svako pokretanje
    print(f"Pokretanje {run}: Najbolji fitness = {best_fitness}")
    print(f"Raspored po jezgrima (1-4): {best_solution}")
    print("-" * 50)

# Priprema podataka za grafikone
all_fitness_histories = np.array(all_fitness_histories)
allf = np.array(allf)

# Grafik 1: Fitness vrednosti svih pokretanja
plt.figure(figsize=(10, 6))
for history in all_fitness_histories:
    plt.semilogx(range(1, generations + 1), history)
plt.title("Kumulativni minimum za 20 pokretanja")
plt.xlabel("Generacija")
plt.ylabel("Fitness vrednosti")
plt.grid(True)
plt.show()
"""
# Grafik: Sve Fitness vrednosti svih pokretanja
plt.figure(figsize=(10, 6))
for history in allf:
    plt.semilogx(history)
plt.title("Fitness vrednosti svih generacija za 20 pokretanja")
plt.xlabel("Generacija")
plt.ylabel("Fitness vrednosti")
plt.grid(True)
plt.show()
"""
# Grafik 2: Srednje najbolje rešenje tokom svih pokretanja
mean_best_fitnesses = np.mean(all_fitness_histories, axis=0)
plt.figure(figsize=(10, 6))
plt.semilogx(range(1, generations + 1), mean_best_fitnesses, label="Srednji najbolji fitness")
plt.title("Srednje najbolje rešenje tokom 20 pokretanja")
plt.xlabel("Generacija")
plt.ylabel("Srednji najbolji fitness")
plt.grid(True)
plt.legend()
plt.show()

# Štampanje globalnog najboljeg rešenja
print("Najbolja vrednost fitness funkcije tokom svih pokretanja:", best_global_fitness)
print("Raspored po jezgrima za najbolji fitness:", best_global_solution)