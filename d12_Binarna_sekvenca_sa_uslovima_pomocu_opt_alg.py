import random

# Ulazna sekvenca X0
X0_str = "1010000100011011000011001110011"
X0 = [int(b) for b in X0_str] #string u listu brojeva
N = len(X0)

# Ciklični pomeraj za k mesta
def cyclic_shift(seq, k):
    k %= N
    return seq[-k:] + seq[:-k]

# Kroskorelacija X0 i x za pomeraj k
def cross_correlation(x0, x, k):
    x_shifted = cyclic_shift(x, k)
    return sum(1 if x0[i] == x_shifted[i] else -1 for i in range(N))

# Autokorelacija sekvence x za pomeraj k
def auto_correlation(x, k):
    x_shifted = cyclic_shift(x, k)
    return sum(1 if x[i] == x_shifted[i] else -1 for i in range(N))

# Provera da li je sekvenca validno rešenje (zadovoljava sve uslove)
def is_valid_solution(x):
    ones = sum(x)
    zeros = N - ones
    if abs(ones - zeros) != 1:
        return False

    for k in range(N):
        c = cross_correlation(X0, x, k)
        if c <= -4 or c >= 6:
            return False

    for k in range(1, N):
        a = auto_correlation(x, k)
        if a <= -18 or a >= 12:
            return False

    return True

# Fitnes funkcija - što manja kazna, to bolje
def fitness(x):
    ones = sum(x)
    zeros = N - ones

    if abs(ones - zeros) != 1:
        return -10000  # Velika kazna za nebalans

    penalties = 0

    for k in range(N):
        c = cross_correlation(X0, x, k)
        if c <= -4:
            penalties += abs(-4 - c)
        elif c >= 6:
            penalties += abs(c - 6)

    for k in range(1, N):
        a = auto_correlation(x, k)
        if a <= -18:
            penalties += abs(-18 - a)
        elif a >= 12:
            penalties += abs(a - 12)

    return -penalties

# Generisanje nasumične sekvence sa balansom 15/16
def create_balanced_random():
    ones_count = random.choice([15, 16])
    seq = [0] * N
    indices = random.sample(range(N), ones_count)
    for idx in indices:
        seq[idx] = 1
    return seq

# Mutacija - zameni jedno 0 i jedno 1 mesto (čuva balans)
def swap_mutation(seq):
    seq = seq[:]
    zeros = [i for i in range(N) if seq[i] == 0]
    ones = [i for i in range(N) if seq[i] == 1]

    if zeros and ones:
        zero_pos = random.choice(zeros)
        one_pos = random.choice(ones)
        seq[zero_pos], seq[one_pos] = seq[one_pos], seq[zero_pos]

    return seq

# Turnirska selekcija - biranje novog roditelja za mutaciju
def tournament_selection(population, fitnesses, tournament_size=4):
    candidates = random.sample(list(zip(population, fitnesses)), tournament_size)
    candidates.sort(key=lambda x: x[1], reverse=True)
    return candidates[0][0]


# Glavni algoritam
def genetic_algorithm(pop_size=200, max_generations=2000):
    # Inicijalna populacija
    population = [create_balanced_random() for _ in range(pop_size)]

    for generation in range(max_generations):
        fitnesses = [fitness(ind) for ind in population]

        # Pronalazimo najbolje rešenje u trenutnoj generaciji
        best_fitness = max(fitnesses)
        best_individual = population[fitnesses.index(best_fitness)]

        if is_valid_solution(best_individual):
            print(f"Pronađeno tačno rešenje u generaciji {generation}!")
            bin_str = "".join(map(str, best_individual))
            dec_value = int(bin_str, 2)
            print("Sekvenca X =", "".join(map(str, best_individual)))
            print("Decimalni zapis =", dec_value)
            return best_individual

        # Nova populacija preko mutacije najboljih iz turnira
        new_population = []
        for _ in range(pop_size):
            parent = tournament_selection(population, fitnesses)
            child = swap_mutation(parent)
            new_population.append(child)

        population = new_population

        if generation % 100 == 0:
            print(f"Generacija {generation}, najbolji fitnes: {best_fitness}")

    print("Nije pronađeno tačno rešenje nakon 2000 generacija.")
    return None

# Pokretanje algoritma
if __name__ == "__main__":
    solution = genetic_algorithm()
