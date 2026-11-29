# Évaluation finale · dev (répétition, aucun fichier de test lu)

Date : 2026-11-29 · script `scripts/final_eval.py` · aucun réglage, composants figés, modèles réentraînés sur le train seul (graine 2026) · durée 330 s.

## Tableau 1 · Résultats par composant

| Composant | Lot | Méthode | Baseline triviale | Métrique | Baseline | Résultat | N |
|---|---|---|---|---|---|---|---|
| Entités (9 étiquettes) | B | règles B3 | pré-annotateur B1 | F1 micro token ↑ | 0,432 | **0,751** | 162 passages |
| Anonymisation | B | `union_seuil` | aucun masquage | taux de fuite ↓ | 100.0% | **6.6%** [3.2% ; 10.7%] | 213 occurrences |
| Type de passage | C | TF-IDF car. + position | classe majoritaire | macro-F1 ↑ | 0,065 | **0,896** | 162 passages |
| Type de passage (Silver) | C | e5 ⊕ TF-IDF car. + position | TF-IDF car. + position (Bronze) | macro-F1 ↑ | 0,896 | **0,948** (Δ +0.052 [+0.021 ; +0.087]) | 162 passages |
| Passage source | C | BM25 | hasard | MRR ↑ | 0,030 | **0,760** (R@5 0,966) | 145 requêtes |
| Fiche | D | gabarit v2 | copie de la source | F1 des éléments ↑ | 0,08 | **0,93** (0 fuite(s)) | 21 fiches |
| Pipeline complet (E) | E | B3 + C + B9 + D | — | fiche F1 ↑ | — | **0,76** (type de passage 0,906, 1 fuite(s), médiane 246 ms) | 21 documents |
| Pipeline Silver (E) | E | B3 + C (e5) + B9 + D | pipeline Bronze | fiche F1 ↑ | 0,76 | **0,79** (type de passage 0,948, 2 fuite(s)) | 21 documents |
| Cas similaires (Silver) | E | LaBSE, termes métier | TF-IDF (Bronze) | P@5 ↑ | 0,20 | **0,36** (Δ +0.16 [+0.04 ; +0.27], MRR 0,60 contre 0,37) | 19 requêtes |
| NER Gold | C | XLM-R v4.1 s42 + bornes | règles B3 | F1 micro token ↑ | 0,751 | **0,838** (Δ +0.087 [+0.024 ; +0.151], XLM-R v4 s42 0,803) | 162 passages |

## Tableau 2 · Par langue

| Composant | Métrique | FR | AR | EN |
|---|---|---|---|---|
| Entités (règles B3) | F1 micro | 0,755 | 0,645 | 0,847 |
| Anonymisation | taux de fuite | 5.4% | 5.8% | 8.6% |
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

Tunisien (arabe) et arabizi : absents du test ; le pipeline lève une alerte s'il en reçoit.
