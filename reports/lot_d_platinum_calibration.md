# Lot D · Platinum : calibration de XLM-R v4.1 et généralisation à un second jeu

XLM-R v4.1 (train v4 + textes libres v4, bornes ponctuation : le modèle NER du Gold) ré-entraîné sur Kaggle pour 3 graines (13, 42, 2026) ; logits exportés, analyse sur CPU : `python generation/calibration_xlmr.py analyser`. Jeux : **dev** (162 passages, 9 étiquettes), **dev externe** (15 % d'`externe_train`, ORG / PERSONNE / SITE, jamais vu à l'entraînement), **tunisien** (60 passages annotés par des humains, réservés à l'évaluation). Le test gelé n'est pas lu. Moyenne ± écart-type sur les 3 graines.

## 1. Généralisation : F1 (harnais officiel, mode token)

| Jeu | F1 micro | Étiquettes évaluées |
|---|---|---|
| dev | 0.846 ± 0.006 | 9 |
| externe | 0.339 ± 0.007 | ORG, PERSONNE, SITE |
| tunisien | 0.350 ± 0.012 | 9 |

### Par étiquette (F1, effectif gold)

| Étiquette | dev | externe | tunisien |
|---|---|---|---|
| ORG | 0.865 ± 0.055 (n=40) | 0.269 ± 0.014 (n=335) | 0.679 ± 0.101 (n=28) |
| PERSONNE | 0.997 ± 0.004 (n=52) | 0.439 ± 0.043 (n=626) | 0.536 ± 0.021 (n=40) |
| SITE | 0.902 ± 0.021 (n=57) | 0.288 ± 0.015 (n=557) | 0.294 ± 0.039 (n=16) |
| DONNEE_SENSIBLE | 0.855 ± 0.025 (n=64) | — | 0.381 ± 0.023 (n=56) |
| PRODUIT | 0.917 ± 0.009 (n=41) | — | 0.000 ± 0.000 (n=2) |
| EQUIPEMENT | 0.809 ± 0.025 (n=63) | — | 0.128 ± 0.075 (n=20) |
| PROCESSUS | 0.529 ± 0.057 (n=44) | — | 0.000 ± 0.000 (n=8) |
| INDICATEUR | 0.842 ± 0.011 (n=42) | — | 0.287 ± 0.020 (n=94) |
| CONTRAINTE | 0.939 ± 0.014 (n=46) | — | 0.025 ± 0.035 (n=20) |

### dev · par langue (F1 micro)

| Groupe | F1 | Passages |
|---|---|---|
| ar | 0.853 ± 0.029 | 54 |
| en | 0.800 ± 0.019 | 53 |
| fr | 0.885 ± 0.015 | 55 |

### dev · par source (F1 micro)

| Groupe | F1 | Passages |
|---|---|---|
| lib | 0.574 ± 0.016 | 20 |
| syn | 0.891 ± 0.010 | 142 |

### externe · par source (F1 micro)

| Groupe | F1 | Passages |
|---|---|---|
| SRC-ANERCORP | 0.303 ± 0.015 | 190 |
| SRC-EUROPEANA | 0.265 ± 0.018 | 195 |
| SRC-SECFILINGS | 0.196 ± 0.027 | 89 |
| SRC-WIKIGOLD | 0.531 ± 0.008 | 100 |

### externe · par langue (F1 micro)

| Groupe | F1 | Passages |
|---|---|---|
| ar | 0.303 ± 0.015 | 190 |
| en | 0.436 ± 0.018 | 189 |
| fr | 0.265 ± 0.018 | 195 |

### tunisien · par écriture (F1 micro)

| Groupe | F1 | Passages |
|---|---|---|
| arabe | 0.419 ± 0.007 | 30 |
| arabizi | 0.276 ± 0.033 | 30 |

## 2. Calibration (ECE à 15 classes ; entités = métrique principale)

Dev : température ajustée par validation croisée à 2 plis par document (jamais mesurée sur ses propres documents). Externe et tunisien : température ajustée sur tout le dev, appliquée telle quelle.

| Jeu | T | ECE entités avant | ECE entités après | Brier entités avant → après | Confiance / exactitude (avant) | ECE sous-mots avant → après |
|---|---|---|---|---|---|---|
| dev | 1.360 ± 0.058 | 0.146 ± 0.002 | 0.106 ± 0.003 | 0.140 ± 0.003 → 0.121 ± 0.002 | 0.956 ± 0.011 / 0.810 ± 0.011 | 0.035 ± 0.002 → 0.017 ± 0.001 |
| externe | 1.360 ± 0.058 | 0.447 ± 0.016 | 0.382 ± 0.025 | 0.394 ± 0.017 → 0.341 ± 0.021 | 0.772 ± 0.012 / 0.325 ± 0.017 | 0.061 ± 0.001 → 0.046 ± 0.003 |
| tunisien | 1.360 ± 0.058 | 0.518 ± 0.020 | 0.442 ± 0.023 | 0.460 ± 0.014 → 0.382 ± 0.015 | 0.855 ± 0.015 / 0.337 ± 0.011 | 0.278 ± 0.020 → 0.230 ± 0.020 |

**Exploratoire (non prévu au protocole du 05/12)** : la confiance sépare-t-elle les entités justes des fausses ? AUROC des entités, confiance avant scaling : dev 0.918 ± 0.011 ; externe 0.716 ± 0.021 ; tunisien 0.778 ± 0.029 (0,5 = hasard, 1 = séparation parfaite).

Températures des plis du dev : graine 13 : A 1.42, B 1.25 ; graine 42 : A 1.33, B 1.23 ; graine 2026 : A 1.45, B 1.41.

### ECE entités · dev · par étiquette (avant → après)

| Groupe | ECE avant | ECE après | Entités prédites |
|---|---|---|---|
| CONTRAINTE | 0.061 ± 0.006 | 0.052 ± 0.011 | 48 |
| DONNEE_SENSIBLE | 0.154 ± 0.029 | 0.131 ± 0.019 | 71 |
| EQUIPEMENT | 0.160 ± 0.032 | 0.125 ± 0.032 | 65 |
| INDICATEUR | 0.182 ± 0.008 | 0.152 ± 0.006 | 47 |
| ORG | 0.105 ± 0.073 | 0.094 ± 0.040 | 39 |
| PERSONNE | 0.009 ± 0.007 | 0.019 ± 0.006 | 52 |
| PROCESSUS | 0.447 ± 0.054 | 0.377 ± 0.044 | 64 |
| PRODUIT | 0.084 ± 0.012 | 0.076 ± 0.017 | 45 |
| SITE | 0.084 ± 0.031 | 0.072 ± 0.042 | 58 |

### ECE entités · dev · par langue (avant → après)

| Groupe | ECE avant | ECE après | Entités prédites |
|---|---|---|---|
| ar | 0.154 ± 0.019 | 0.117 ± 0.027 | 159 |
| en | 0.176 ± 0.021 | 0.136 ± 0.016 | 164 |
| fr | 0.112 ± 0.013 | 0.090 ± 0.008 | 165 |

### ECE entités · dev · par source (avant → après)

| Groupe | ECE avant | ECE après | Entités prédites |
|---|---|---|---|
| lib | 0.391 ± 0.024 | 0.342 ± 0.028 | 75 |
| syn | 0.102 ± 0.006 | 0.071 ± 0.003 | 413 |

### ECE entités · externe · par source (avant → après)

| Groupe | ECE avant | ECE après | Entités prédites |
|---|---|---|---|
| SRC-ANERCORP | 0.443 ± 0.028 | 0.372 ± 0.037 | 680 |
| SRC-EUROPEANA | 0.597 ± 0.014 | 0.541 ± 0.018 | 398 |
| SRC-SECFILINGS | 0.437 ± 0.026 | 0.361 ± 0.029 | 140 |
| SRC-WIKIGOLD | 0.315 ± 0.015 | 0.251 ± 0.023 | 402 |

### ECE entités · tunisien · par écriture (avant → après)

| Groupe | ECE avant | ECE après | Entités prédites |
|---|---|---|---|
| arabe | 0.456 ± 0.011 | 0.381 ± 0.006 | 156 |
| arabizi | 0.589 ± 0.040 | 0.515 ± 0.048 | 137 |

![Diagramme de fiabilité](figures/lot_d_platinum_fiabilite.png)

## 3. Lecture

Lecture, décision et limites : `docs/rapport_platinum_lot_d.md` (section du rapport, une page).
