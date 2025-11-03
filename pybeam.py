import numpy as np
import matplotlib.pyplot as plt

L = 10.0
# lista de cargas concentradas: [P (kN), a (m)]
cargas = [
    (10.0, 3.0),
    (5.0, 7.0)
]


# Supondo apoios em A=0 e B=L (biapoiada)
# Equilíbrio de forças verticais:

P_total = sum(P for P, a in cargas)

# Equilíbrio de momentos em A: RB*L = sum(P_i * a_i) -> RB = sum(Pa)/L
sum_Pa = sum(P * a for P, a in cargas)
RB = sum_Pa / L
RA = P_total - RB

# discretização
x = np.linspace(0, L, 1000)
V = np.zeros_like(x)
M = np.zeros_like(x)

for i, xi in enumerate(x):
    # Cortante: soma das reações e cargas à esquerda de xi
    Vx = RA
    Mx = RA * xi
    for P, a in cargas:
        if xi >= a:
            Vx -= P
            Mx -= P * (xi - a)
    V[i] = Vx
    M[i] = Mx

# plot
fig, (ax1, ax2) = plt.subplots(2,1, figsize=(8,6))
ax1.plot(x, V); ax1.set_title("Cortante V(x)"); ax1.grid()
ax2.plot(x, M); ax2.set_title("Momento M(x)"); ax2.grid()
plt.tight_layout(); plt.show()
