# Rock Paper Scissors  
Projet réalisé dans le cadre du cursus **Machine Learning with Python** de freeCodeCamp.

L’objectif est de développer une fonction `player()` capable d’anticiper les coups d’un adversaire en analysant son historique, puis de jouer le coup optimal pour le battre. Le programme doit obtenir **au moins 60% de victoires** contre plusieurs bots utilisant des stratégies différentes.

---

## 🎯 Objectifs du projet

À partir des fichiers fournis par freeCodeCamp, le programme doit :

✔️ **1. Analyser l’historique des coups adverses**  
Stocker les coups précédents pour identifier des patterns récurrents.

✔️ **2. Implémenter une stratégie prédictive**  
Utiliser un modèle Markov d’ordre 2 pour prédire le prochain coup de l’adversaire.

✔️ **3. Jouer le coup optimal**  
Répondre systématiquement par le coup qui bat la prédiction.

✔️ **4. Battre les 4 bots officiels**  
- Quincy (séquence fixe)  
- Kris (copie du dernier coup)  
- Mrugesh (analyse de fréquence)  
- Abbey (Markov d’ordre 2)

---

## 🧠 Stratégie utilisée

La stratégie repose sur un **modèle Markov d’ordre 2** :

- On observe les **deux derniers coups** de l’adversaire.  
- On recherche ce pattern dans l’historique complet.  
- On identifie le coup le plus probable qui suit ce pattern.  
- On joue automatiquement **le coup qui bat cette prédiction**.

Cette approche est :

- simple  
- robuste  
- compatible avec les tests freeCodeCamp  
- efficace contre les quatre bots  

---

## 📁 Structure du projet

```
.
├── RPS.py              # Fonction player() à soumettre
├── RPS_game.py         # Moteur du jeu (fourni par freeCodeCamp)
├── main.py             # Script pour tester localement
├── test_module.py      # Tests unitaires freeCodeCamp
└── README.md           # Documentation du projet
```

---

## 🚀 Exécution

### ▶️ Tester le bot localement

```bash
python3 main.py
```

### ▶️ Lancer les tests officiels

```bash
python3 test_module.py
```

---

## 🧪 Exemple d’utilisation

```python
from RPS import player

player("R")  # Exemple d’appel
```

---

## 📚 Références

Projet issu du curriculum **Machine Learning with Python** de freeCodeCamp.  
Les bots adverses et les tests unitaires sont fournis par freeCodeCamp.

---

## Auteur

**Honnygloire MBOMBOTO TO HOUNDA**  
