import math
import random
import matplotlib.pyplot as plt

# Vremena trajanja procesa
t = [227, 316, 797, 676, 391, 332, 598, 186, 672, 941, 248,
     948, 667, 95, 441, 886, 697, 326, 733, 220, 81, 159, 340,
     465, 266, 815, 193, 129, 91, 598, 854, 601, 931, 724,
     860, 929, 546, 937, 494, 273, 451, 665, 330, 903, 257,
     339, 258, 355, 5, 628, 282, 68, 616, 176, 304, 440, 150,
     217, 474, 476, 255, 297, 279, 260, 482, 211, 495, 246,
     838, 180, 862, 178, 750, 611, 209, 759, 249, 85, 618,
     536, 634, 174, 248, 684, 80, 875, 428, 618, 313, 178, 9,
     210, 870, 972, 441, 378, 275, 966, 58, 408]

# Funkcija za izračunavanje ukupnog vremena izvršenja na svakom procesoru
def get_max_load(processors, t):
    loads = [0] * 4
    for i in range(len(processors)):
        loads[processors[i] - 1] += t[i]
    return max(loads)

# Funkcija za generisanje novog rešenja (premestanje procesa sa jednog procesora na drugi)
def perturb(processors):
    # Pomerimo dva nasumična procesa
    idx1, idx2 = random.sample(range(len(processors)), 2)

    # Premestimo procese sa jednog procesora na drugi
    new_processor1 = random.randint(1, 4)
    new_processor2 = random.randint(1, 4)

    while new_processor1 == processors[idx1]:  # Osiguraj da premestimo na drugi procesor
        new_processor1 = random.randint(1, 4)
    while new_processor2 == processors[idx2]:  # Osiguraj da premestimo na drugi procesor
        new_processor2 = random.randint(1, 4)

    processors[idx1] = new_processor1
    processors[idx2] = new_processor2
    return processors

# Algoritam simuliranog kaljenja
def simulated_annealing(t, num_processors=4, initial_temp=500000, cooling_rate=0.995, max_iter=10000):
    # Početna raspodela: dodeljujemo procese nasumično procesorima
    processors = [random.randint(1, 4) for _ in range(len(t))]

    # Početna temperatura i trenutni maksimalni load
    temp = initial_temp
    current_max_load = get_max_load(processors, t)
    best_processors = processors
    best_max_load = current_max_load

    # Simulirano kaljenje
    all_max_loads = [best_max_load]  # Save the max load for the current iteration

    for iteration in range(max_iter):
        # Generišemo novo rešenje perturbacijom trenutne raspodele
        new_processors = perturb(processors.copy())

        # Računamo novo maksimalno opterećenje
        new_max_load = get_max_load(new_processors, t)

        # Ako je novo rešenje bolje, prihvatamo ga
        if new_max_load < current_max_load:
            processors = new_processors
            current_max_load = new_max_load
        else:
            # Ako nije bolje, prihvatamo sa određenom verovatnoćom
            probability = math.exp((current_max_load - new_max_load) / temp)
            if random.random() < probability:
                processors = new_processors
                current_max_load = new_max_load

        # Ažuriramo najbolje rešenje
        if current_max_load < best_max_load:
            best_processors = processors
            best_max_load = current_max_load

        # Save the current max load for plotting
        all_max_loads.append(best_max_load)

        # Hlađenje temperature
        temp *= cooling_rate

    return best_processors, best_max_load, all_max_loads

# Funkcija za ponovljeno kaljenje
def repeated_annealing(t, num_repeats=20):
    best_processors = None
    best_max_load = float('inf')  # Start with a very high value for best max load
    all_runs_max_loads = []  # To save the max loads from all runs

    for i in range(num_repeats):
        processors, max_load, max_loads = simulated_annealing(t)

        # Save the max load for this run
        all_runs_max_loads.append(max_loads)

        # Update the best processors and max load if this run is better
        if max_load < best_max_load:
            best_processors = processors
            best_max_load = max_load

    return best_processors, best_max_load, all_runs_max_loads

# Pokretanje ponovljenog kačenja
best_processors, best_max_load, _ = repeated_annealing(t, 10)
print(f"\nNajbolja raspodela: {best_processors}")
print(f"Najveće opterećenje na procesoru: {best_max_load}")

# Calculate and plot cumulative minimum for all runs
_,_,all_runs_max_loads = repeated_annealing(t)
cumulative_min = [min(run[i] for run in all_runs_max_loads) for i in range(len(all_runs_max_loads[0]))]

# Plot the cumulative minimum
plt.figure(figsize=(10, 6))
for run_max_loads in all_runs_max_loads:
    plt.semilogx(run_max_loads)  # Plot each individual run in light gray
plt.title('Cumulative Minimum for 20 Repeated Annealing Runs')
plt.xlabel('Iteration')
plt.ylabel('Maximum Load')
plt.legend()
plt.grid(True)
plt.show()

# Calculate and plot the average best solution on semilogx scale
average_best_load = [sum(run[i] for run in all_runs_max_loads) / len(all_runs_max_loads) for i in range(len(all_runs_max_loads[0]))]

plt.figure(figsize=(10, 6))
plt.semilogx(range(1, len(average_best_load) + 1), average_best_load, label='Average Best Solution', color='blue', linewidth=2)
plt.title('Average Best Solution Over 20 Runs (Semilogx Scale)')
plt.xlabel('Iteration')
plt.ylabel('Average Maximum Load')
plt.legend()
plt.grid(True)
plt.show()