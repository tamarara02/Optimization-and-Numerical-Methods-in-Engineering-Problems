from scipy.optimize import linprog

cene =[
    [2, 3.2, 2.4],
    [0, 1.6, 4.8],
    [1.6, 0, 2.8],
    [2.8, 0.8, 2],
    [4.8, 2.8, 0]
]
racunari = [700, 500, 100, 800, 400]
kapacitet= 900

costs = [
    2, 3.2, 2.4,  # Fab 1 -> Cen 2, Fab 1 -> Cen 3, Fab 1 -> Cen 5
    0, 1.6, 4.8,  # Fab 2 -> Cen 2, Fab 2 -> Cen 3, Fab 2 -> Cen 5
    1.6, 0, 2.8,  # Fab 3 -> Cen 2, Fab 3 -> Cen 3, Fab 3 -> Cen 5
    2.8, 0.8, 2,  # Fab 4 -> Cen 2, Fab 4 -> Cen 3, Fab 4 -> Cen 5
    4.8, 2.8, 0   # Fab 5 -> Cen 2, Fab 5 -> Cen 3, Fab 5 -> Cen 5
]

# Ograničenja po fabrikama (ukupan broj računara koji treba poslati iz svake fabrike)
A_eq = [
    [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # Fab 1 (x12, x13, x15)
    [0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],  # Fab 2 (x22, x23, x25)
    [0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0],  # Fab 3 (x32, x33, x35)
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0],  # Fab 4 (x42, x43, x45)
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]   # Fab 5 (x52, x53, x55)
]

# Broj proizvedenih računara po fabrikama
b_eq = racunari

# Ograničenja na kapacitet centara
A_ub = [
    [1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0],  # Centar 2 (x12, x22, x32, x42, x52)
    [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0],  # Centar 3 (x13, x23, x33, x43, x53)
    [0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]   # Centar 5 (x15, x25, x35, x45, x55)
]

# Ograničenja na kapacitete centara
b_ub = [kapacitet] * 3  # 3 centra, svaki može primiti maksimalno 900 računara

# Rešavanje problema linearnog programiranja
result = linprog(c=costs, A_eq=A_eq, b_eq=b_eq, A_ub=A_ub, b_ub=b_ub, method='highs-ds')

# Ispis rezultata
print("Minimalna cena transporta:", result.fun)
print("Raspored transporta po fabrikama i centrima:")
for i in range(5):
    for j in range(3):
        print(f"Fabrika {i+1} -> Centar {j+2}: {result.x[i*3 + j]:.2f} računara")

x_values = result.x  # Dobijeni brojevi računara iz rešenja

# Formiramo string u željenom formatu
x_result = tuple(f"{x:.2f}" for x in x_values)

# Ispisujemo rezultat
print("\n")
print(f"x = ({', '.join(x_result)})")