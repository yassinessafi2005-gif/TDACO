# Optimisation par colonies de fourmis (ACO) — 2 exercices

Implémentation en Python de deux exercices résolus par **ACO** (Ant Colony Optimization).

## Contenu

| Fichier | Description |
|---|---|
| `ex1_tsp_aco.py` | TSP à 4 villes : 2 premières itérations, 3 configurations (α, β) × 3 valeurs de ρ |
| `ex2_knapsack_aco.py` | Choix de modules (sac à dos 0/1) par ACO + vérification par énumération |
| `requirements.txt` | Dépendances (numpy) |

## Installation et exécution

```bash
pip install -r requirements.txt
python ex1_tsp_aco.py
python ex2_knapsack_aco.py
```

## Exercice 1 — TSP (A, B, C, D)

Distances : AB=6, AC=5, AD=8, BC=4, BD=4, CD=5.

Configurations (Q = 20, τ₀ = 1) :
- (a) α=1, β=1
- (b) α=1, β=5
- (c) α=5, β=1

avec ρ ∈ {10⁻³, 10⁻², 10⁻¹}.

**Hypothèses** : 4 fourmis (une par ville de départ), visibilité η = 1/d, évaporation τ ← (1−ρ)τ puis dépôt Q/L par arête.

**Conclusions**
- β élevé → comportement glouton (suit les arêtes courtes), convergence rapide mais risque de solution sous-optimale.
- α élevé → forte exploitation de la phéromone, peu d'exploration, risque de stagnation.
- α = β donne le meilleur compromis exploration / exploitation.
- ρ faible → mémoire longue (risque de stagnation) ; ρ fort → oubli rapide (plus d'exploration). Sur 2 itérations seulement, l'effet de ρ est faible.

## Exercice 2 — Choix de modules (sac à dos 0/1)

| Module i | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Crédits cᵢ | 8 | 5 | 2 | 7 | 4 |
| Volume horaire hᵢ | 24 | 20 | 30 | 40 | 12 |

Capacité : 50 heures.

1. **Type de problème** : optimisation combinatoire, sac à dos 0/1.
2. **Espace de recherche** : 2⁵ = 32 solutions.
3. **Formulation** :
   max Σ cᵢxᵢ  s.c.  Σ hᵢxᵢ ≤ 50,  xᵢ ∈ {0,1}.
4. **ACO**
   - (a) Composantes d'une solution : les modules choisis.
   - (b) Distance : d(i,j) = |hᵢ/cᵢ − hⱼ/cⱼ| + 1, visibilité η = 1/d.
     Fourmi ayant le module 1 (α = β = τ₀ = 2) :

     | Module | 2 | 3 | 4 | 5 |
     |---|---|---|---|---|
     | Probabilité | 0,1882 | 0,0045 | 0,0546 | 0,7528 |

     Avec test de faisabilité (26 h restantes) : p₂ = 0,2 ; p₅ = 0,8.
   - (c) Solution {1,2} : 44 h, 13 crédits ⇒ **Δτ₁₂ = Q · 13**.
     (dépôt proportionnel à la qualité de la solution — hypothèse)

**Résultat** : modules {1, 2}, 13 crédits, 44 h — identique à l'optimum exact par énumération.
