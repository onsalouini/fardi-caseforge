# Tableau de bord du palier Gold (FARDI CaseForge, projet 7)

**État final au 29/11/2026 : palier Gold clôturé** (tag `palier-gold`). Les quatre lots ont livré leur travail Gold sur `main` (PR n° 34 à 52). Le jeu tunisien a été terminé et mesuré **après le gel** du lot B, ce qui est déclaré comme écart au plan. **Évaluation finale unique sur le test gelé faite le 01/12/2026, en équipe** (section 5) ; reste la soutenance.

**Règles de mesure**
- Toutes les mesures sont faites sur le **dev** (162 passages, 21 documents), qui n'a pas changé depuis le Silver, sauf le transfert vers le tunisien, mesuré sur le jeu tunisien (évaluation seulement).
- Le test gelé (`test-gele-v3`, 206 passages) n'a été lu **qu'une fois**, le 01/12/2026, par `scripts/final_eval.py` (exécution n° 1, commit `20c413d`), après le tag et un pré-enregistrement (section 5).
- Chaque chiffre renvoie au rapport qui le produit. Le détail est dans `experiments.md`.
- Les comparaisons utilisent un bootstrap apparié par document (IC 95 %), et 3 graines (13, 42, 2026) pour les modèles appris.
- L'usage d'assistants IA est déclaré dans chaque carte, notamment dans `docs/carte_donnees_v4.md`, section 5.

Légende : ✅ fait et mesuré · 🟡 fait en partie · ⏳ pas fait · ❌ cible non atteinte (résultat négatif rapporté)

## 1. Vue d'ensemble par lot

| Lot | Responsable | Travail Gold | Résultat clé (dev) | Rapport | État |
| --- | --- | --- | --- | --- | --- |
| A · Données | Boutheina | générateur v4, train v4 gelé, jeux de robustesse, kappa, train v4.1 gelé, carte de données v4 | train 496 → **736** (v4) → **978** passages (v4.1, + 242 textes libres) ; kappa **0,821** (synthétiques) et **0,695** (textes libres) | [`gold_kappa_v4.md`](gold_kappa_v4.md), [`gold_kappa_v4_1.md`](gold_kappa_v4_1.md), [`../docs/carte_donnees_v4.md`](../docs/carte_donnees_v4.md) | ✅ |
| B · Anonymisation | Ali | dev externe et ablation (G1), outils et jeu tunisien (G2), garde-fou du test (G3), XLM-R v4 (G4), ré-identification (G5, G5 bis), robustesse et transfert (G6), audit du lot A (G7) | fuite **2,5 → 1,3 %** avec XLM-R v4 ; N3 **100 %** (généralisation non retenue) ; tunisien : fuite **43,6 %** (après le gel) | `results/lotb_gold/`, [`../docs/carte_modele_lotB.md`](../docs/carte_modele_lotB.md) | ✅ |
| C · NER | Ghayth | bornes, courbe, RQ1, robustesse, explications, sélection active, **ablation v4.1**, audit du lot D | **XLM-R v4.1 + bornes 0,837 ± 0,006** (modèle Gold), v4 0,809, règles 0,701 | [`lotC_gold_rq1.md`](lotC_gold_rq1.md), [`lot_d_gold_textes_libres_xlmr.md`](lot_d_gold_textes_libres_xlmr.md), [`audit_lotD_gold.md`](audit_lotD_gold.md) | ✅ |
| D · LLM | Ons | 40 textes libres, abstention, LLM-juge, contrôle des ajouts et omissions, RQ2, robustesse, audit du lot B | fiche LLM **0,871** contre gabarit 0,815 sur les entrées du pipeline ; abstention **95 %** ; juge hybride 83,5 % | [`lot_d_gold.md`](lot_d_gold.md) | ✅ |
| E · Intégration et audit | Boutheina | intégration des branches Gold, palier Gold dans Studio, anonymisation Gold dans le pipeline (écart I1), audit du lot C, ce tableau | bout en bout sur le dev : fuite **6,6 → 0,9 %**, 0 entité sensible dans la fiche ; explications visibles dans Studio | [`gold_bout_en_bout.md`](gold_bout_en_bout.md), [`audit_lotC_gold.md`](audit_lotC_gold.md) | ✅ |

## 2. Les neuf exigences du Gold (état final)

| Exigence (source) | Cible | Résultat | État |
| --- | --- | --- | --- |
| Audit de ré-identification (P7) | N3 ≤ 50 % pour une perte de fiche ≤ 3 points | base N3 21 / 21 ; meilleure variante N3 12,7 % sur le texte mais perte de fiche **3,7 pt** ; règle fixée d'avance appliquée telle quelle → `generaliser: false` | ❌ |
| Contrôle des ajouts et des omissions (P7) | précision et rappel ≥ 0,80 sur 40 fiches | rappel **1,00** sur 63 erreurs injectées ; contre les relecteurs, omissions P 0,80 à 1,00 mais R 0,15 à 0,36, ajouts 0 / 4 ; branché dans Studio | ❌ contre les humains |
| Robustesse aux abréviations et à la mise en page (P7) | perte ≤ 5 points de F1 NER, fuite ≤ +1 point | XLM-R v4 : abréviations −2,5 ✅, OCR −6,5, mise en page −5,2 ; anonymisation `union_seuil` : abréviations +6,6 pt (arabe 5,8 → 26,1 %) ; système d'anonymisation gelé non mesuré (section 4) | 🟡 |
| Validation humaine et LLM-juge (P7, règle commune) | accord juge–humains ≥ accord humains − 10 points | juge hybride **83,5 %**, humains **82 %** ; mais un juge « toujours accepter » obtient déjà 78,8 %, et les décisions sont identiques aux règles seules ; juge LLM seul 62 % / 60 % (négatif) | ✅ avec réserve |
| Transfert vers le tunisien (règle commune) | écart fr → tunisien avec IC 95 % | 60 passages (arabe et arabizi), kappa **0,636** ; fuite `union_seuil` **43,6 %** [37,3 ; 49,7] contre 6,6 % au dev, noms de personne **90 %** ; **mesuré après le gel** | ✅ après le gel, résultat négatif |
| Abstention (règle commune) | ≥ 80 % d'abstentions correctes, aucune invention | **95 %** (40 / 42, IC [0,84 ; 0,99]), 0 invention **détectée par le contrôle lexical** | ✅ |
| Explications (règle commune) | explications visibles dans Studio | 30 cas par gradients intégrés (lot C, modèle v4), onglet de Studio (PR n° 39) | ✅ |
| Audit complet et Limitations (règle commune) | audits croisés et section Limitations | 4 audits croisés : C par Boutheina, B par Ons, A et intégration par Ali (17 OK, 0 bloquant), D par Ghayth (10 constats, 0 bloquant) ; limitations en section 6 | ✅ |
| Question de recherche (règle commune) | RQ1 et RQ2, 3 graines, bootstrap | **RQ1** : XLM-R v4 + bornes 0,809 contre règles 0,701 ; v4.1 0,837 (gain démontré sur 2 graines sur 3). **RQ2** : rédaction directe 4,6 % d'éléments inventés détectés contre 0 % en extraction | ✅ |

**Bilan : 6 exigences tenues (dont 2 avec réserve), 1 en partie, 2 non atteintes, rapportées telles quelles.**

## 3. Données (lot A)

| Jeu | Contenu | Méthode d'annotation | Usage |
| --- | --- | --- | --- |
| `data/gold/synth_v4/` | 30 documents, 240 passages, 678 entités | construction (offsets exacts), graine 2027 | train |
| `data/gold/libres_v4/` | 40 documents, 242 passages (41 % en arabe) | rédaction Qwen2.5-7B, pré-annotation par script, vérification par Ons, 4 règles arbitrées | train v4.1 |
| `data/gold/train_v4/` | **736 passages** | — | train **gelé** (22/11) |
| `data/gold/train_v4_1/` | **978 passages**, 0 doublon | — | train **gelé** (25/11) ; **modèle Gold du lot C** |
| `data/gold/robustesse/` | 3 × 162 passages du dev perturbés | étiquettes recalées | évaluation seulement |
| `data/lotb/tunisien/` | 60 passages (30 situations × arabizi / arabe), rédigés par Ali | double annotation à l'aveugle (Ali, Boutheina), arbitrage par Ali | évaluation seulement |

**Accords entre annotateurs** (kappa au token, rapportés tels quels)

| Jeu | Annotateurs | Kappa | Étiquettes sensibles | Cible 0,70 |
| --- | --- | --- | --- | --- |
| synthétiques v4 | Boutheina – Ons | **0,821** | — | ✅ |
| textes libres v4 | Boutheina – Ali | **0,695** (fr 0,720, ar 0,697, en 0,662) | DONNEE_SENSIBLE 0,96, SITE 0,89, ORG 0,88, PERSONNE 0,74 | ❌ |
| tunisien | Ali – Boutheina | **0,636** (arabizi 0,658, arabe 0,607) | PERSONNE 0,86, SITE 0,86, ORG 0,82, DONNEE_SENSIBLE 0,77 | ❌ |

Même constat sur les trois jeux : **les étiquettes à anonymiser font consensus, les étiquettes métier (CONTRAINTE, PROCESSUS, PRODUIT) non.**

## 4. Robustesse et transfert

| Brique | Mesure (dev) | Abréviations | OCR | Mise en page | Rapport |
| --- | --- | --- | --- | --- | --- |
| NER par règles (B3) | F1 token 0,701 | −5,6 ❌ | −5,6 ❌ | −1,1 ✅ | [`gold_robustesse.md`](gold_robustesse.md) |
| XLM-R v4 + bornes (3 graines) | F1 token 0,809 | −2,5 ✅ | −6,5 ❌ | −5,2 ❌ | [`lotC_gold_robustesse.md`](lotC_gold_robustesse.md) |
| Anonymisation `union_seuil` | fuite 6,6 % | +6,6 ❌ | +1,9 | +0,5 ✅ | `results/lotb_gold/g6_robustesse.md` |
| Fiche LLM Gold | F1 des éléments | −4,0 ✅ | −11,2 ❌ | −0,6 ✅ | [`lot_d_gold_robustesse.md`](lot_d_gold_robustesse.md) |

**Transfert vers le tunisien** (`union_seuil`, `results/lotb_gold/g6_tunisien.md`) : fuite **43,6 %** contre 6,6 % au dev ; PERSONNE 90 % (36 / 40, noms avec « Si », « Lella »), DONNEE_SENSIBLE 37,5 % ; lettres arabes 48,6 %, arabizi 38,6 % (écart non démontré, p ≈ 0,09).

**Non mesuré** : le système d'anonymisation gelé (`union_fichier` + XLM-R) sur les jeux perturbés et sur le tunisien, faute de prédictions XLM-R pour ces textes ; la robustesse et les explications du lot C restent mesurées sur v4, pas sur v4.1.

## 5. Évaluation finale sur le test gelé (01/12/2026)

Exécution unique, en équipe (Ali, Boutheina, Ghayth, Ons), depuis le PC de Ghayth, au commit `20c413d`, après le pré-enregistrement du 28/11 (`experiments.md`) et une répétition sur le dev qui a redonné les chiffres attendus (0,838 / 0,803 / 0,9 %). Chiffres repris de [`final_eval_test.md`](final_eval_test.md), sans nouveau calcul. Test : 27 documents, 206 passages.

| Brique | Dev | Test gelé | Hypothèse pré-enregistrée |
| --- | --- | --- | --- |
| NER Gold : XLM-R v4.1 s42 + bornes contre règles B3 (F1 micro) | 0,838 contre 0,751 | **0,776** contre 0,675 ; écart +0,101 [+0,063 ; +0,143], p = 0,001 | **H1 confirmée** |
| Anonymisation Gold (`union_fichier` + XLM-R v4 s42) contre `union_seuil` (fuite) | 0,9 % contre 6,6 % | **5,1 %** [2,2 ; 9,1] contre 12,1 % [7,0 ; 18,3] | H2 dans le sens prévu (IC de chaque système, pas d'IC apparié) |
| Fiche par gabarit (entrées de référence) | 0,93 | **0,88** | **H3 non démontrée** (−5 pt, pas de seuil fixé) |
| Type de passage, e5 ⊕ TF-IDF + position (macro-F1) | 0,948 | **0,944** | — |
| Cas similaires LaBSE (P@5) | 0,36 | **0,37** | — |
| Pipeline complet Bronze / Silver (fiche F1) | 0,76 / 0,79 | **0,71 / 0,73** | — |

**Lecture** : les deux briques Gold gardent leur avantage sur des documents jamais vus (NER +0,10 sur les règles, fuite plus que divisée par deux). Tous les scores baissent un peu : le test contient plus de textes libres (31 % des mentions d'entités contre 13 % au dev), là où le système est le plus faible (NER `lib_` 0,575, fuite Gold `lib_` 20,7 %). Non évalués sur le test : la fiche LLM (GPU), le juge, la RQ2, la robustesse et le tunisien, qui restent des mesures du dev ou de leur propre jeu.

## 6. Limitations (5 dimensions)

1. **Données.**
   - Les ajouts du train v4 sont synthétiques ; ceux du v4.1 sont rédigés par un LLM, pas par des enseignants. Le dev ne compte que 3 documents `lib_` : les conclusions sur les textes libres sont des tendances (l'audit D7 a fait retirer un p de 0,036 qui ne mesurait que la résolution du bootstrap).
   - 18 des 21 fiches de référence du dev ajoutent « sur six mois » absent du document (audit D4) ; les données de référence sont gelées, et la même pénalité touchera probablement le LLM sur le test.
   - Le jeu tunisien compte 30 contenus écrits deux fois : ce ne sont pas 60 observations indépendantes.
2. **Annotation.**
   - Deux kappas sur trois sous la cible (0,695 et 0,636), rapportés tels quels ; les désaccords portent sur les étiquettes métier.
   - Les 4 règles arbitrées des textes libres n'ont pas été re-mesurées. Le gold tunisien a été arbitré par Ali seul, qui en est aussi le rédacteur et le premier annotateur : il penche vers son annotation.
3. **Anonymisation.**
   - Ré-identification non tenue (N3 100 %).
   - **Sur du tunisien, l'anonymisation ne tient pas** (fuite 43,6 %, 90 % des noms de personne) : relecture humaine obligatoire.
   - Le gel Gold (XLM-R v4) ne sert qu'aux documents du dev ; un texte tapé dans Studio garde le Bronze. Le modèle Gold du lot C est v4.1, l'anonymisation reste gelée sur v4 (v4.1 non mesuré en anonymisation).
4. **Mesures.**
   - Les « 0 invention » signifient « aucune invention détectée par le contrôle lexical », dont le rappel face aux relecteurs est nul (audit D5).
   - Le juge hybride ne bat la base « toujours accepter » (78,8 %) que de 4,8 points (audit D6).
   - Abstention et robustesse du LLM sur une seule graine ; post-traitement des bornes trouvé sur le dev (risque faible, audit C4).
5. **Évaluation.** Une seule exécution sur le test gelé, avec une graine (42) pour les modèles Gold ; la fiche LLM n'y est pas évaluée ; H3 n'avait pas de seuil chiffré (leçon : chiffrer le seuil de chaque hypothèse pré-enregistrée).

## 7. Écarts au plan

| Prévu | Fait | Raison |
| --- | --- | --- |
| Gold bouclé le 29/11 | validation le 23/11, travaux et clôture le 29/11 | date de validation avancée |
| Train v4 ≈ 1 000 passages en un seul gel | v4 à 736 passages (22/11), puis v4.1 à 978 passages (25/11) | laisser au lot C le temps de réentraîner ; textes libres arrivés après |
| Gel du v4.1 si kappa des textes libres ≥ 0,70 | gel avec kappa 0,695, après arbitrage à trois | décision d'équipe (`experiments.md`, 25/11) |
| Généralisation ciblée (G5) | annulée (G5 bis), `generaliser: false` | le premier résultat reposait sur un défaut du gabarit du lot D |
| Jeu tunisien mesuré avant le gel | terminé et mesuré **après le gel** du lot B (28/11 au soir) | 60 passages écrits le 28/11 ; déclaré dans le bilan du lot B |
| Arbitrage du tunisien à deux | arbitrage par Ali seul | calendrier ; déclaré dans `experiments.md` |
| Robustesse du système d'anonymisation gelé | non mesurée | pas de prédictions XLM-R des jeux perturbés ni du tunisien |

## 8. Après le tag

| Qui | Quoi |
| --- | --- |
| Tous | ✅ évaluation finale unique sur le test gelé, faite le 01/12/2026 (section 5) |
| Ali, Boutheina | mémos de soutenance (ceux d'Ons et de Ghayth sont sur `main`) |
| Tous | soutenance |
