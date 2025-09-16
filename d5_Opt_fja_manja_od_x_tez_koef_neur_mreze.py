import math
import random
import matplotlib.pyplot as plt
from scipy.optimize import minimize


def outnm(x, weights):
    w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, w14, w15, w16 = weights

    a1 = math.tanh(x * w1 + w6)
    a2 = math.tanh(x * w2 + w7)
    a3 = math.tanh(x * w3 + w8)
    a4 = math.tanh(x * w4 + w9)
    a5 = math.tanh(x * w5 + w10)

    y = w16 + w11 * a1 + w12 * a2 + w13 * a3 + w14 * a4 + w15 * a5
    return y


def optf(weights, data):
    mse = 0
    for line in data:
        values = line.split()
        Xin = float(values[0])
        Ytraining = float(values[1])
        Yout= outnm(Xin, weights)
        mse += (Yout - Ytraining) ** 2
    return mse / len(data)


with open('IOA05_data.txt', 'r') as file:
    lines = file.readlines()

initial_weights = [random.uniform(-10, 10) for _ in range(16)]
#print(initial_weights)

bounds = [(-10, 10) for _ in range(len(initial_weights))]

while(1):
    result = minimize(optf, initial_weights, args=(lines,), method='nelder-mead', bounds=bounds,
                      options={'disp': True, 'maxfev': 10000})

    for index, weight in enumerate(result.x):
        initial_weights[index] = weight
    print("Minimum MSE:", result.fun)
    print("Convergence success:", result.success)
    print("Message:", result.message)
    if result.fun < 5e-4:
        print("Success!\n")
        break
    else:
        print("Try again\n")

print("Optimal weights: [ ")
for weight in result.x:
    print(f"{weight:.15f}")
print("]")


x_values = [x / 100 for x in range(-100, 101)]
yout_values = []
ytraining_values = []


for x in x_values:
    Yout = None
    for line in lines:
        values = line.split()
        Xin = float(values[0])
        Yout_temp = float(values[1])
        if abs(Xin - x) < 0.01:
            Yout = Yout_temp
            break

    if Yout is not None:
        Ytraining = outnm(x, result.x)
        yout_values.append(Yout)
        ytraining_values.append(Ytraining)

if len(yout_values) == len(ytraining_values):
    plt.figure(figsize=(10, 6))
    plt.plot(x_values[:len(yout_values)], yout_values, label='Yout', color='blue')
    plt.plot(x_values[:len(ytraining_values)], ytraining_values, label='Ytraining', color='red', linestyle='--')
    plt.xlabel('X values')
    plt.ylabel('Output values')
    plt.title('Comparison of Yout and Ytraining')
    plt.legend()
    plt.grid()
    plt.xlim(-1, 1)
    plt.ylim(min(min(yout_values), min(ytraining_values)), max(max(yout_values), max(ytraining_values)))
    plt.show()
else:
    print("Yout and Ytraining have different lengths:", len(yout_values), len(ytraining_values))