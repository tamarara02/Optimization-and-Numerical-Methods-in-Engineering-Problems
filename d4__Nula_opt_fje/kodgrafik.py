
import numpy as np
import matplotlib.pyplot as plt
import math

I0=4.72e-9
a=1.22
IL=7.24
Rs=218.5e-3
Rsh=144.2
e = math.e
U=0

U_values = np.linspace(0, 30, 250)  # 250 points between 0 and 30
f_values = []

for U in U_values:
    f = -IL + I0 * (math.exp(U / a) - 1) + (U / Rsh)
    f_values.append(f)


plt.figure(figsize=(10, 6))
plt.plot(U_values, f_values, label='f(U)', color='blue')
plt.title('Graph of f vs. U')
plt.xlabel('U')
plt.ylabel('f')
plt.grid(True)
plt.legend()
plt.show()
