# Platinum · Lot D (Ons) : calibration de XLM-R et généralisation à un second jeu

**Question.** Le modèle NER du Gold (XLM-R v4.1) sait-il quand il se trompe, et tient-il hors de notre corpus ?
**Protocole** fixé avant la mesure (`experiments.md`, 05/12/2026) : XLM-R v4.1 ré-entraîné avec les réglages du Gold
(3 graines, Kaggle), logits analysés sur CPU (`generation/calibration_xlmr.py`). Trois jeux de mise au point, le
test gelé n'étant pas relu : le **dev** (162 passages), le **dev externe** (574 passages de presse et de rapports
publics, ORG / PERSONNE / SITE, fr / ar / en, jamais vus par le modèle) et le **jeu tunisien** (60 passages annotés
par des humains, réservés à l'évaluation). Détail et ventilations : `reports/lot_d_platinum_calibration.md`.

## Résultats (moyenne ± écart-type sur 3 graines)

| Jeu | F1 micro (mode token) | ECE entités avant | après scaling (T ≈ 1,36) | Confiance / exactitude | AUROC* |
|---|---|---|---|---|---|
| Dev | **0,846 ± 0,006** | 0,146 ± 0,002 | **0,106 ± 0,003** | 0,956 / 0,810 | 0,918 ± 0,011 |
| Dev externe | **0,339 ± 0,007** | 0,447 ± 0,016 | 0,382 ± 0,025 | 0,772 / 0,325 | 0,716 ± 0,021 |
| Tunisien | **0,350 ± 0,012** | 0,518 ± 0,020 | 0,442 ± 0,023 | 0,855 / 0,337 | 0,778 ± 0,029 |

\* Exploratoire, non prévu au protocole : capacité de la confiance à séparer entités justes et fausses (0,5 = hasard).
Sur le dev, la T est ajustée sur une moitié des documents et mesurée sur l'autre ; sur les deux autres jeux, la T du
dev est appliquée telle quelle. Le scaling ne change pas les prédictions : la F1 est identique avant et après.

**Ventilations clés.**
- Par langue, dev : fr 0,885, ar 0,853, en 0,800.
- Par source, dev : syn 0,891, lib 0,574.
- Externe :
  - par corpus : WikiGold (en) 0,531, ANERCorp (ar) 0,303, Europeana (fr) 0,265, SEC (en) 0,196 ;
  - précision 0,337, rappel 0,341.
- Tunisien :
  - par écriture : lettres arabes 0,419, arabizi 0,276 ;
  - par étiquette : ORG 0,679 et PERSONNE 0,536, mais CONTRAINTE 0,025.
- ECE la plus haute au dev : PROCESSUS (0,447), textes libres (0,391).

## Lecture

1. **Le modèle est surconfiant.** Au dev, il annonce 96 % de confiance pour 81 % d'entités justes. Une seule
   température (T ≈ 1,36) réduit l'ECE des entités de 0,146 à 0,106, sans la ramener près de 0. L'ECE des
   sous-mots, elle, paraît bonne (0,035), car elle est dominée par les mots hors entité ; c'est pourquoi les
   entités sont la métrique principale.
2. **Il ne généralise pas hors du domaine CaseForge.** La F1 tombe de 0,846 à 0,339 sur la presse publique, et à
   0,350 en tunisien, avec une précision aussi basse que le rappel.
   - Explication plausible, non vérifiée : des conventions d'annotation différentes (dans la presse, tout pays ou
     toute institution est annoté ; notre guide vise des sites et des entreprises industriels), et l'arabizi, absent
     du train.
   - Nous ne présentons donc pas XLM-R v4.1 comme un NER généraliste.
3. **La température du dev ne se transfère pas.** Elle réduit l'ECE hors domaine (0,447 → 0,382 ; 0,518 → 0,442),
   mais la confiance reste très au-dessus de l'exactitude.
4. **La confiance reste utile pour trier (exploratoire).** Avec une AUROC de 0,92 au dev et de 0,72 à 0,78 hors
   domaine, classer les entités par confiance croissante met les erreurs en tête de la relecture.

**Décision.**
- Appliquer T ≈ 1,36 avant tout usage de la confiance de XLM-R, par exemple pour la sélection active du lot C.
- Utiliser la confiance pour **ordonner** la relecture humaine, jamais comme seuil d'acceptation automatique.
- Hors domaine, la relecture humaine reste obligatoire.

**Limites.**
- Un seul tirage des deux plis du dev.
- Dev externe limité à 3 étiquettes.
- Jeu tunisien de 60 passages, avec des effectifs faibles par étiquette (PRODUIT n = 2, PROCESSUS n = 8) : aucune
  conclusion par étiquette.
- ECE sensible au nombre de classes (15).
- Le modèle a été ré-entraîné : dev 0,846 contre 0,837 pour le v4.1 du Gold, qui avait été mesuré sur le même dev.
