# Lot B Gold · G6 partie B : anonymisation gelée sur le jeu tunisien et code-switché

**Split : jeu tunisien (data/lotb/tunisien/tunisien.jsonl, évaluation seulement)** ; 60 passages, 12 documents. Évaluation seulement, configuration gelée inchangée, pas de version propre (donc pas de Δ). Commande : `python -m scripts.g6_robustesse tunisien`. Une tranche de moins de 30 occurrences sensibles est signalée « ⚠ n < 30 » : pas de conclusion.

## (a) union_seuil

| Jeu | Fuite (fuites / occ.) | IC 95 % | Totales / partielles | Sur-masquage | F1 car. | Précision / rappel |
|---|---|---|---|---|---|---|
| tunisien | **43,6 %** (61 / 140) | [37,3 ; 49,7] | 46 / 15 | 42,2 % | 0,393 | 0,475 / 0,336 |

#### (a) union_seuil · fuite, % (fuites / occurrences)

| Tranche | tunisien |
|---|---|
| ORG ⚠ n < 30 | 0,0 (0 / 28) |
| PERSONNE | 90,0 (36 / 40) |
| SITE ⚠ n < 30 | 25,0 (4 / 16) |
| DONNEE_SENSIBLE | 37,5 (21 / 56) |
| ar | 43,6 (61 / 140) |
| tun | 43,6 (61 / 140) |

#### (a) union_seuil · F1 stricte au caractère

| Tranche | tunisien |
|---|---|
| ORG | 0,600 |
| PERSONNE | 0,136 |
| SITE | 0,615 |
| DONNEE_SENSIBLE | 0,330 |
| ar | 0,393 |
| tun | 0,393 |

#### (a) union_seuil · sur-masquage

| Tranche | tunisien |
|---|---|
| ar | 42,2 % |
| tun | 42,2 % |

Annexe « passages mixtes » (champ `lang`, n < 30 : pas de conclusion) : 70 occurrences sensibles ; fuites : tunisien 27.

#### Par écriture

| Écriture | Passages | Fuite (fuites / occ.) | IC 95 % | Sur-masquage | F1 car. |
|---|---|---|---|---|---|
| arabe | 30 | 48,6 % (34 / 70) | [45,2 ; 53,6] | 35,7 % | 0,367 |
| arabizi | 30 | 38,6 % (27 / 70) | [30,0 ; 49,4] | 46,6 % | 0,415 |
| latin ⚠ n < 30 | 0 | – | – | – | – |


## Comparaison appariée et analyse d'erreurs (ajout manuel du 28/11/2026, hors script)

Calcul à part sur les sorties de `union_seuil` ci-dessus ; relancer le script réécrit ce fichier sans cette section.

- **Appariement arabizi / arabe** (70 occurrences sensibles jumelles, même passage, même étiquette, même rang) : fuite dans les deux écritures 24, arabe seulement 10, arabizi seulement 3, aucune 33. McNemar exact sur 13 paires discordantes : p ≈ 0,09, **différence non démontrée** (tendance : plus de fuite en lettres arabes).
- **PERSONNE (36 / 40 fuites)** : presque tous les noms tunisiens avec titre fuient, dans les deux écritures (« Si Mourad », « Lella Amel », « السي مراد », « لالّة أمل », « سي حاتم », « Lella Sonia »…). Les règles et le CRF ne reconnaissent ni les titres tunisiens ni ces prénoms en contexte dialectal.
- **DONNEE_SENSIBLE (21 / 56)** : les fuites sont des numéros de lot ou de contrat (15, « lot L-2024-118 », « اللوط G-2024-19 ») et des prix (6) ; **aucun téléphone ni e-mail ne fuit**.
- **SITE (4 / 16)** : zones industrielles écrites « ZI … » (« ZI Poudriere 2 » deux fois, « ZI ثينة », « ZI سيدي عبد الحميد »).
- **ORG (0 / 28)** : toutes masquées ; le déclencheur « Sté » / « شركة » suffit.
- Hypothèses (note d'avant mesure) : H1 confirmée (43,6 % contre 6,6 % au dev propre) ; H2 contredite ; H3 confirmée pour ORG, contredite pour PERSONNE.
- Limites : 12 documents, 30 contenus écrits deux fois (occurrences non indépendantes), un seul rédacteur, arbitrage par une seule personne (Ali), kappa 0,636 sous la cible.