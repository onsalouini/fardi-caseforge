# Section du rapport · Lot C (Ghayth) · Étude d'utilité auprès d'enseignants (Platinum)

Deux versions préparées **avant la collecte**. On garde **une seule** des deux dans le rapport final, selon ce qui a
réellement eu lieu, et on supprime l'autre. Aucun chiffre ne figure ici avant l'analyse : chaque valeur vient de
`docs/lot_c_etude_utilite/resultats/resultats.md`, produit par `scripts/lot_c/analyze_responses.py` sur l'export réel.

---

## Version A · des réponses existent (≈ 1 page)

### Étude d'utilité des fiches auprès d'enseignants

**Question.** Les fiches produites par CaseForge seraient-elles utiles à un enseignant, sont-elles exactes, et combien
de temps faut-il pour les corriger ? Les mesures automatiques (F1 des éléments de fiche, 0,88 au test pour le
gabarit) comparent la fiche à une référence ; elles ne disent pas si un enseignant s'en servirait.

**Protocole** (fixé avant la collecte, `docs/lot_c_etude_utilite/protocole.md`). [À REMPLIR APRÈS ANALYSE : n]
enseignants volontaires (sur [À REMPLIR APRÈS ANALYSE : nombre contactés] contactés), hors équipe, ont évalué 5 fiches
produites par le pipeline Gold (type de passage e5, anonymisation `union_fichier`, gabarit v2) à partir de 5 documents
du dev tirés avec une graine fixe (2026 ; 2 fr, 2 en, 1 ar ; `fiches/selection.json`), sans choix à la main. Pour
chaque fiche : utilité et exactitude (Likert 1 à 5), erreurs relevées, temps de correction (minutes), commentaire.
Consentement recueilli en ligne, identifiants anonymes (E1…), aucune donnée personnelle dans le dépôt.

**Résultats** (médiane [min-max] ; moyenne ± écart-type).

| Critère | n | Médiane [min-max] | Moyenne ± écart-type |
|---|---|---|---|
| Utilité (1 à 5) | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] |
| Exactitude (1 à 5) | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] |
| Temps de correction (min) | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] | [À REMPLIR APRÈS ANALYSE] |

- Par fiche : [À REMPLIR APRÈS ANALYSE : fiche la mieux et la moins bien notée, avec leur médiane ; écart entre
  langues s'il est visible, sans conclusion vu n].
- Erreurs les plus souvent relevées : [À REMPLIR APRÈS ANALYSE : types et nombre de fiches].
- Accord entre évaluateurs (alpha de Krippendorff ordinal) : [À REMPLIR APRÈS ANALYSE : valeur pour l'utilité et
  l'exactitude, ou « non calculé, moins de 3 évaluateurs »]. Avec 5 fiches, cette valeur est très instable.
- Figure : `resultats/resultats.png` (notes par fiche, un point par évaluateur).

**Ce que disent les enseignants** (synthèse qualitative, par thèmes ; citations anonymisées).
- [À REMPLIR APRÈS ANALYSE : thème 1, nombre d'enseignants, citation courte]
- [À REMPLIR APRÈS ANALYSE : thème 2, …]
- [À REMPLIR APRÈS ANALYSE : thème 3, …]

**Lecture.** [À REMPLIR APRÈS ANALYSE : deux ou trois phrases, sans généraliser au-delà de l'échantillon. Rapprocher
des mesures automatiques : par exemple si les erreurs relevées correspondent aux omissions que le contrôle du Lot D
signale, ou au « sur six mois » ajouté par les fiches de référence.]

**Limites.** Échantillon minuscule (n = [À REMPLIR APRÈS ANALYSE], 5 fiches) : résultats descriptifs, aucun test de
significativité. Enseignants volontaires et proches de l'équipe (biais favorable possible). Documents du dev,
surtout synthétiques. Pas de groupe contrôle : on ne sait pas si CaseForge fait gagner du temps par rapport à une
fiche écrite à la main. Temps auto-déclaré. Une seule fiche en arabe, ordre des fiches identique pour tous.
[À REMPLIR APRÈS ANALYSE : écarts au protocole, retraits, fiches non lues pour cause de langue.]

---

## Version B · aucun enseignant disponible (pour « Limites et perspectives », ≈ 1 page)

### Étude d'utilité auprès d'enseignants : non réalisée

**Étude d'utilité non réalisée, faute d'enseignants disponibles ; protocole prêt (voir annexe).**

Les mesures du projet sont automatiques : la fiche par gabarit obtient une F1 des éléments de 0,88 sur le test gelé
(0,93 au dev), et le pipeline complet 0,73 (`reports/final_eval_test.md`). Elles indiquent si la fiche ressemble à une
référence, pas si un enseignant la jugerait utile, exacte, ni combien de temps il passerait à la corriger. Le
palier Platinum prévoyait de mesurer ces trois points auprès de 3 à 5 enseignants ; aucun n'a pu participer dans les
délais du projet [préciser : nombre d'enseignants contactés et raison, sans nom].

Nous ne rapportons donc **aucun résultat** d'utilité perçue, et nous ne présentons pas les scores automatiques comme
une mesure d'utilité. C'est une limite du travail : la valeur pédagogique des fiches n'est pas démontrée.

**Ce qui est prêt et peut être lancé tel quel** (annexe, dossier `docs/lot_c_etude_utilite/`) :
- un protocole écrit avant toute collecte (`protocole.md`) : population, critères d'inclusion, déroulé de 25 minutes,
  échelles, consentement, anonymisation, droit de retrait, conservation, analyse prévue, limites ;
- le questionnaire et le texte de consentement, prêts pour Google Forms, et un script qui crée le formulaire
  (`questionnaire.md`, `create_form.gs`) ;
- 5 fiches tirées de façon reproductible dans le dev (graine 2026, `scripts/lot_c/select_fiches.py`, aucune fuite
  d'entité sensible détectée dans les fiches) ;
- le script d'analyse (`scripts/lot_c/analyze_responses.py`), testé uniquement sur des données fictives clairement
  marquées, qui refuse de tourner sans réponse réelle consentie.

**Perspective.** Mener l'étude après la soutenance avec 3 à 5 enseignants de l'ESPRIM, puis l'étendre : comparer
la fiche CaseForge à une fiche écrite à la main (groupe contrôle) pour mesurer un gain de temps, et inclure des
documents réels de partenaires anonymisés plutôt que des documents synthétiques.
