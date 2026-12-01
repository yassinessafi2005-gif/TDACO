"""
Exercice 1 - ACO pour le TSP (4 villes A,B,C,D)
Deux premieres iterations, 3 configurations (alpha, beta) x 3 valeurs de rho.
"""
import random
import numpy as np

NAMES = "ABCD"
# AB=6, AC=5, AD=8, BC=4, BD=4, CD=5
D = np.array([[0, 6, 5, 8],
              [6, 0, 4, 4],
              [5, 4, 0, 5],
              [8, 4, 5, 0]], dtype=float)

CONFIGS = {"a": (1, 1), "b": (1, 5), "c": (5, 1)}   # (alpha, beta)
RHOS = (1e-3, 1e-2, 1e-1)
Q, TAU0 = 20, 1.0


def tour_length(tour):
    return sum(D[tour[i], tour[(i + 1) % len(tour)]] for i in range(len(tour)))


def aco_tsp(alpha, beta, rho, q=Q, tau0=TAU0, n_iter=2, n_ants=4, seed=0):
    """Retourne (matrice de pheromone, meilleure tournee, longueur)."""
    rng = random.Random(seed)
    n = len(D)
    eta = np.zeros_like(D)
    eta[D > 0] = 1.0 / D[D > 0]                     # visibilite = 1/d
    tau = np.full((n, n), tau0)
    np.fill_diagonal(tau, 0.0)
    best, best_len = None, float("inf")

    for _ in range(n_iter):
        tours = []
        for k in range(n_ants):                      # une fourmi par ville de depart
            cur = k % n
            tour = [cur]
            while len(tour) < n:
                cand = [j for j in range(n) if j not in tour]
                w = [tau[cur, j] ** alpha * eta[cur, j] ** beta for j in cand]
                cur = rng.choices(cand, weights=w)[0]
                tour.append(cur)
            tours.append(tour)

        tau *= (1 - rho)                             # evaporation
        for t in tours:                              # depot : Q / L
            L = tour_length(t)
            for i in range(n):
                a, b = t[i], t[(i + 1) % n]
                tau[a, b] += q / L
                tau[b, a] += q / L
            if L < best_len:
                best, best_len = t, L
    return tau, best, best_len


if __name__ == "__main__":
    for name, (alpha, beta) in CONFIGS.items():
        for rho in RHOS:
            tau, best, L = aco_tsp(alpha, beta, rho)
            path = "".join(NAMES[i] for i in best)
            off = tau[~np.eye(len(D), dtype=bool)]
            print(f"({name}) alpha={alpha} beta={beta} rho={rho:<6} "
                  f"tournee={path} L={L:.0f}  tau_min={off.min():.2f} tau_max={off.max():.2f}")
