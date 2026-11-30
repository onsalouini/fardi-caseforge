# Évaluation finale · dev (répétition, aucun fichier de test lu)

Date : 2026-11-30 · script `scripts/final_eval.py` · aucun réglage, composants figés, modèles réentraînés sur le train seul (graine 2026) · durée 114 s.

## Tableau 1 · Résultats par composant

| Composant | Lot | Méthode | Baseline triviale | Métrique | Baseline | Résultat | N |
|---|---|---|---|---|---|---|---|
| Entités (9 étiquettes) | B | règles B3 | pré-annotateur B1 | F1 micro token ↑ | 0,432 | **0,751** | 162 passages |
| Anonymisation | B | `union_seuil` | aucun masquage | taux de fuite ↓ | 100.0% | **6.6%** [3.2% ; 10.7%] | 213 occurrences |
| Anonymisation Gold | B | `union_fichier` (règles ∪ XLM-R v4 s42) | `union_seuil` | taux de fuite ↓ | 6.6% | **0.9%** [0.0% ; 3.0%] (sur-masquage 9.5%, F1 car. 0,851) | 213 occurrences |
| Type de passage | C | TF-IDF car. + position | classe majoritaire | macro-F1 ↑ | 0,065 | **0,896** | 162 passages |
| Type de passage (Silver) | C | e5 ⊕ TF-IDF car. + position | TF-IDF car. + position (Bronze) | macro-F1 ↑ | 0,896 | **0,948** (Δ +0.052 [+0.021 ; +0.087]) | 162 passages |
| Passage source | C | BM25 | hasard | MRR ↑ | 0,030 | **0,760** (R@5 0,966) | 145 requêtes |
| Fiche | D | gabarit v2 | copie de la source | F1 des éléments ↑ | 0,08 | **0,93** (0 fuite(s)) | 21 fiches |
| Pipeline complet (E) | E | B3 + C + B9 + D | — | fiche F1 ↑ | — | **0,76** (type de passage 0,906, 1 fuite(s), médiane 152 ms) | 21 documents |
| Pipeline Silver (E) | E | B3 + C (e5) + B9 + D | pipeline Bronze | fiche F1 ↑ | 0,76 | **0,79** (type de passage 0,948, 2 fuite(s)) | 21 documents |
| Cas similaires (Silver) | E | LaBSE, termes métier | TF-IDF (Bronze) | P@5 ↑ | 0,20 | **0,36** (Δ +0.16 [+0.04 ; +0.27], MRR 0,60 contre 0,37) | 19 requêtes |
| NER Gold | C | XLM-R v4.1 s42 + bornes | règles B3 | F1 micro token ↑ | 0,751 | **0,838** (Δ +0.087 [+0.024 ; +0.151], XLM-R v4 s42 0,803) | 162 passages |

## Tableau 2 · Par langue

| Composant | Métrique | FR | AR | EN |
|---|---|---|---|---|
| Entités (règles B3) | F1 micro | 0,755 | 0,645 | 0,847 |
| Anonymisation | taux de fuite | 5.4% | 5.8% | 8.6% |
| Anonymisation Gold | taux de fuite | 0.0% | 2.9% | 0.0% |
| Type de passage | macro-F1 | 0,767 | 1,000 | 0,903 |
| Type de passage (e5) | macro-F1 | 0,899 | 1,000 | 0,942 |
| Passage source | MRR | 0,789 | 0,716 | 0,775 |
| Fiche (gabarit) | F1 des éléments | 0,94 | 0,89 | 0,96 |
| Pipeline complet | fiche F1 | 0,72 | 0,69 | 0,89 |
| Pipeline Silver | fiche F1 | 0,77 | 0,69 | 0,91 |
| Cas similaires (LaBSE) | P@5 | 0,43 | 0,34 | 0,30 |
| NER Gold (XLM-R v4.1) | F1 micro | 0,883 | 0,829 | 0,799 |

## Tableau 3 · NER Gold (Lot C) : XLM-R v4.1 graine 42 + bornes, mode token

Bootstrap apparié par document (règles B3 → XLM-R v4.1, 1000 tirages, 21 documents) : Δ micro +0.087, IC 95 % [+0.024 ; +0.151], p = 0.005. XLM-R v4 graine 42 (entrée de la section 2 bis) donné pour information.

| Groupe | Support | règles B3 | XLM-R v4 s42 | **XLM-R v4.1 s42** |
|---|---|---|---|---|
| micro | 449 | 0,751 | 0,803 | **0,838** |
| langue ar | 145 | 0,645 | 0,805 | **0,829** |
| langue en | 150 | 0,847 | 0,773 | **0,799** |
| langue fr | 154 | 0,755 | 0,831 | **0,883** |
| source lib | 59 | 0,574 | 0,559 | **0,567** |
| source syn | 390 | 0,772 | 0,844 | **0,884** |
| CONTRAINTE | 46 | 0,694 | 0,958 | **0,936** |
| DONNEE_SENSIBLE | 64 | 0,770 | 0,761 | **0,803** |
| EQUIPEMENT | 63 | 0,475 | 0,773 | **0,835** |
| INDICATEUR | 42 | 0,889 | 0,851 | **0,818** |
| ORG | 40 | 0,816 | 0,892 | **0,907** |
| PERSONNE | 52 | 0,939 | 0,981 | **0,990** |
| PROCESSUS | 44 | 0,585 | 0,430 | **0,604** |
| PRODUIT | 41 | 0,911 | 0,874 | **0,897** |
| SITE | 57 | 0,768 | 0,847 | **0,800** |

## Tableau 4 · Anonymisation Gold (Lot B) : `union_fichier` (règles ∪ XLM-R v4 s42) contre `union_seuil`

Options du gel Gold (24/11, `generaliser: false`) lues dans `configs/anonymization.yaml`. Fuite : une occurrence sensible gold fuit si un de ses caractères non blancs reste visible ; IC 95 % par bootstrap des documents. Passages sans prédiction XLM-R (absents du fichier NER du split, règles seules) : 9.

| Système | Fuite | IC 95 % | Totales / partielles | Sur-masquage | F1 car. |
|---|---|---|---|---|---|
| `union_seuil` | 6.6% (14 / 213) | [3.2% ; 10.7%] | 9 / 5 | 21.9% | 0,628 |
| **`union_fichier` Gold** | 0.9% (2 / 213) | [0.0% ; 3.0%] | 1 / 1 | 9.5% | 0,851 |

| Tranche | Fuite `union_seuil` | Fuite Gold | F1 car. `union_seuil` | F1 car. Gold |
|---|---|---|---|---|
| ORG | 7.5% (3 / 40) | 0.0% (0 / 40) | 0,633 | 0,864 |
| PERSONNE | 1.9% (1 / 52) | 0.0% (0 / 52) | 0,949 | 0,923 |
| SITE | 8.8% (5 / 57) | 0.0% (0 / 57) | 0,842 | 0,790 |
| DONNEE_SENSIBLE | 7.8% (5 / 64) | 3.1% (2 / 64) | 0,060 | 0,844 |
| langue ar | 5.8% (4 / 69) | 2.9% (2 / 69) | 0,551 | 0,736 |
| langue en | 8.6% (6 / 70) | 0.0% (0 / 70) | 0,682 | 0,925 |
| langue fr | 5.4% (4 / 74) | 0.0% (0 / 74) | 0,647 | 0,887 |
| source lib ⚠ n < 30 | 33.3% (7 / 21) | 9.5% (2 / 21) | 0,703 | 0,791 |
| source syn | 3.6% (7 / 192) | 0.0% (0 / 192) | 0,620 | 0,858 |

Annexe « passages mixtes » (champ `lang`, pas de conclusion si n < 30) : 5 occurrences sensibles ; fuites `union_seuil` 0, Gold 0.

Tunisien (arabe) et arabizi : absents du test ; le pipeline lève une alerte s'il en reçoit.
