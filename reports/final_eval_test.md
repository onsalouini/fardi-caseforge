# Évaluation finale · test gelé `test-gele-v3`

Date : 2026-12-01 · script `scripts/final_eval.py` · aucun réglage, composants figés, modèles réentraînés sur le train seul (graine 2026) · durée 207 s.

## Tableau 1 · Résultats par composant

| Composant | Lot | Méthode | Baseline triviale | Métrique | Baseline | Résultat | N |
|---|---|---|---|---|---|---|---|
| Entités (9 étiquettes) | B | règles B3 | pré-annotateur B1 | F1 micro token ↑ | 0,369 | **0,675** | 206 passages |
| Anonymisation | B | `union_seuil` | aucun masquage | taux de fuite ↓ | 100.0% | **12.1%** [7.0% ; 18.3%] | 256 occurrences |
| Anonymisation Gold | B | `union_fichier` (règles ∪ XLM-R v4 s42) | `union_seuil` | taux de fuite ↓ | 12.1% | **5.1%** [2.2% ; 9.1%] (sur-masquage 11.9%, F1 car. 0,785) | 256 occurrences |
| Type de passage | C | TF-IDF car. + position | classe majoritaire | macro-F1 ↑ | 0,062 | **0,880** | 206 passages |
| Type de passage (Silver) | C | e5 ⊕ TF-IDF car. + position | TF-IDF car. + position (Bronze) | macro-F1 ↑ | 0,880 | **0,944** (Δ +0.064 [+0.038 ; +0.092]) | 206 passages |
| Passage source | C | BM25 | hasard | MRR ↑ | 0,028 | **0,789** (R@5 0,973) | 186 requêtes |
| Fiche | D | gabarit v2 | copie de la source | F1 des éléments ↑ | 0,09 | **0,88** (0 fuite(s)) | 27 fiches |
| Pipeline complet (E) | E | B3 + C + B9 + D | — | fiche F1 ↑ | — | **0,71** (type de passage 0,884, 1 fuite(s), médiane 209 ms) | 27 documents |
| Pipeline Silver (E) | E | B3 + C (e5) + B9 + D | pipeline Bronze | fiche F1 ↑ | 0,71 | **0,73** (type de passage 0,944, 1 fuite(s)) | 27 documents |
| Cas similaires (Silver) | E | LaBSE, termes métier | TF-IDF (Bronze) | P@5 ↑ | 0,14 | **0,37** (Δ +0.23 [+0.12 ; +0.34], MRR 0,70 contre 0,28) | 24 requêtes |
| NER Gold | C | XLM-R v4.1 s42 + bornes | règles B3 | F1 micro token ↑ | 0,675 | **0,776** (Δ +0.101 [+0.063 ; +0.143], XLM-R v4 s42 0,736) | 206 passages |

## Tableau 2 · Par langue

| Composant | Métrique | FR | AR | EN |
|---|---|---|---|---|
| Entités (règles B3) | F1 micro | 0,702 | 0,592 | 0,729 |
| Anonymisation | taux de fuite | 12.0% | 8.6% | 15.7% |
| Anonymisation Gold | taux de fuite | 5.4% | 4.9% | 4.8% |
| Type de passage | macro-F1 | 0,783 | 0,959 | 0,880 |
| Type de passage (e5) | macro-F1 | 0,872 | 0,985 | 0,959 |
| Passage source | MRR | 0,813 | 0,760 | 0,795 |
| Fiche (gabarit) | F1 des éléments | 0,89 | 0,88 | 0,86 |
| Pipeline complet | fiche F1 | 0,66 | 0,69 | 0,79 |
| Pipeline Silver | fiche F1 | 0,68 | 0,69 | 0,82 |
| Cas similaires (LaBSE) | P@5 | 0,35 | 0,38 | 0,37 |
| NER Gold (XLM-R v4.1) | F1 micro | 0,815 | 0,755 | 0,753 |

## Tableau 3 · NER Gold (Lot C) : XLM-R v4.1 graine 42 + bornes, mode token

Bootstrap apparié par document (règles B3 → XLM-R v4.1, 1000 tirages, 27 documents) : Δ micro +0.101, IC 95 % [+0.063 ; +0.143], p = 0.001. XLM-R v4 graine 42 (entrée de la section 2 bis) donné pour information.

| Groupe | Support | règles B3 | XLM-R v4 s42 | **XLM-R v4.1 s42** |
|---|---|---|---|---|
| micro | 573 | 0,675 | 0,736 | **0,776** |
| langue ar | 184 | 0,592 | 0,768 | **0,755** |
| langue en | 188 | 0,729 | 0,720 | **0,753** |
| langue fr | 201 | 0,702 | 0,721 | **0,815** |
| source lib | 177 | 0,490 | 0,494 | **0,575** |
| source syn | 396 | 0,746 | 0,854 | **0,868** |
| CONTRAINTE | 63 | 0,720 | 0,835 | **0,968** |
| DONNEE_SENSIBLE | 80 | 0,707 | 0,756 | **0,734** |
| EQUIPEMENT | 83 | 0,380 | 0,734 | **0,733** |
| INDICATEUR | 60 | 0,698 | 0,597 | **0,687** |
| ORG | 52 | 0,681 | 0,869 | **0,878** |
| PERSONNE | 61 | 0,931 | 0,960 | **0,992** |
| PROCESSUS | 60 | 0,667 | 0,439 | **0,517** |
| PRODUIT | 51 | 0,727 | 0,796 | **0,860** |
| SITE | 63 | 0,672 | 0,775 | **0,741** |

## Tableau 4 · Anonymisation Gold (Lot B) : `union_fichier` (règles ∪ XLM-R v4 s42) contre `union_seuil`

Options du gel Gold (24/11, `generaliser: false`) lues dans `configs/anonymization.yaml`. Fuite : une occurrence sensible gold fuit si un de ses caractères non blancs reste visible ; IC 95 % par bootstrap des documents. Passages sans prédiction XLM-R (absents du fichier NER du split, règles seules) : 6.

| Système | Fuite | IC 95 % | Totales / partielles | Sur-masquage | F1 car. |
|---|---|---|---|---|---|
| `union_seuil` | 12.1% (31 / 256) | [7.0% ; 18.3%] | 16 / 15 | 22.0% | 0,573 |
| **`union_fichier` Gold** | 5.1% (13 / 256) | [2.2% ; 9.1%] | 6 / 7 | 11.9% | 0,785 |

| Tranche | Fuite `union_seuil` | Fuite Gold | F1 car. `union_seuil` | F1 car. Gold |
|---|---|---|---|---|
| ORG | 11.5% (6 / 52) | 1.9% (1 / 52) | 0,583 | 0,819 |
| PERSONNE | 1.6% (1 / 61) | 0.0% (0 / 61) | 0,923 | 0,912 |
| SITE | 14.3% (9 / 63) | 1.6% (1 / 63) | 0,750 | 0,701 |
| DONNEE_SENSIBLE | 18.8% (15 / 80) | 13.8% (11 / 80) | 0,077 | 0,742 |
| langue ar | 8.6% (7 / 81) | 4.9% (4 / 81) | 0,452 | 0,652 |
| langue en | 15.7% (13 / 83) | 4.8% (4 / 83) | 0,636 | 0,902 |
| langue fr | 12.0% (11 / 92) | 5.4% (5 / 92) | 0,628 | 0,804 |
| source lib | 39.7% (23 / 58) | 20.7% (12 / 58) | 0,571 | 0,576 |
| source syn | 4.0% (8 / 198) | 0.5% (1 / 198) | 0,574 | 0,852 |

Annexe « passages mixtes » (champ `lang`, pas de conclusion si n < 30) : 21 occurrences sensibles ; fuites `union_seuil` 3, Gold 2.

Tunisien (arabe) et arabizi : absents du test ; le pipeline lève une alerte s'il en reçoit.
