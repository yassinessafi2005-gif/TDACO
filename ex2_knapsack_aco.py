"""
Exercice 2 - Choix de modules (sac a dos 0/1) resolu par ACO.
max sum(c_i x_i)  s.c.  sum(h_i x_i) <= 50,  x_i in {0,1}
"""
import itertools
import random
import numpy as np

C = np.array([8, 5, 2, 7, 4])        # credits
H = np.array([24, 20, 30, 40, 12])   # volume horaire
CAP = 50
RATIO = H / C


def dist(i, j):
    """Distance entre deux composantes : |h_i/c_i - h_j/c_j| + 1"""
    return abs(RATIO[i] - RATIO[j]) + 1


def transition_probs(i, deja, alpha, beta, tau0, feasible_only=False):
    """Probabilites p(i->j) avec eta = 1/d. Modules numerotes a partir de 1."""
    cand = [j for j in range(len(C)) if j not in deja]
    if feasible_only:
        cand = [j for j in cand if H[deja].sum() + H[j] <= CAP]
    w = np.array([tau0 ** alpha * (1 / dist(i, j)) ** beta for j in cand])
    return {j + 1: float(p) for j, p in zip(cand, w / w.sum())}


def aco_knapsack(n_ants=10, n_iter=50, alpha=1, beta=2, rho=0.1, q=1, tau0=1.0, seed=1):
    rng = random.Random(seed)
    n = len(C)
    tau = np.full((n, n), tau0)
    best, best_val = None, -1
    for _ in range(n_iter):
        sols = []
        for _ in range(n_ants):
            cur = rng.randrange(n)
            sol, load = [cur], H[cur]
            while True:
                cand = [j for j in range(n) if j not in sol and load + H[j] <= CAP]
                if not cand:
                    break
                w = [tau[cur, j] ** alpha * (1 / dist(cur, j)) ** beta for j in cand]
                nxt = rng.choices(cand, weights=w)[0]
                sol.append(nxt)
                load += H[nxt]
                cur = nxt
            sols.append(sol)
        tau *= (1 - rho)
        for s in sols:
            val = C[s].sum()
            if val > best_val:
                best, best_val = sorted(s), val
            for a, b in zip(s, s[1:]):
                tau[a, b] += q * val         # depot proportionnel aux credits
                tau[b, a] += q * val
    return best, best_val


def brute_force():
    subsets = (s for r in range(len(C) + 1) for s in itertools.combinations(range(len(C)), r)
               if H[list(s)].sum() <= CAP)
    return max(subsets, key=lambda s: C[list(s)].sum())


if __name__ == "__main__":
    print("Q4b - fourmi ayant le module 1 (alpha=beta=tau0=2)")
    p = transition_probs(0, [0], alpha=2, beta=2, tau0=2)
    print("  sans test de faisabilite :", {k: round(v, 4) for k, v in p.items()})
    p = transition_probs(0, [0], alpha=2, beta=2, tau0=2, feasible_only=True)
    print("  avec test de faisabilite :", {k: round(v, 4) for k, v in p.items()})

    print("\nQ4c - depot sur l'arete 1-2 : solution {1,2} -> credits =", C[[0, 1]].sum(),
          "=> delta_tau = Q * 13")

    best, val = aco_knapsack()
    print("\nACO   : modules", [i + 1 for i in best], "| credits =", val, "| heures =", H[best].sum())
    opt = brute_force()
    print("Exact : modules", [i + 1 for i in opt], "| credits =", C[list(opt)].sum(),
          "| heures =", H[list(opt)].sum())
