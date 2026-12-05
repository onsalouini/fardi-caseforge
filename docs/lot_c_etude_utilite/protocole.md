# Protocole · Étude d'utilité des fiches CaseForge auprès d'enseignants (Lot C, Platinum)

Responsable : Ghayth Mahmoud (Lot C). Protocole écrit **avant toute collecte** ; il ne change plus une fois la première
réponse reçue (tout écart est déclaré dans `experiments.md` et dans la section du rapport).

## 1. Objectif

Mesurer, auprès de vrais enseignants, si les fiches pédagogiques produites par CaseForge sont **utiles** pour préparer
une étude de cas, **exactes** par rapport au document source, et **combien de temps** il faut pour les corriger avant
usage en classe. Les mesures automatiques du projet (F1 des éléments de fiche : 0,88 au test pour le gabarit, 0,73
pour le pipeline Silver) disent si la fiche ressemble à la référence ; elles ne disent pas si un enseignant s'en
servirait. Cette étude est exploratoire : elle ne teste aucune hypothèse et ne sert à régler aucun composant.

Questions :
- **Q1** : les enseignants jugent-ils les fiches utiles (Likert 1 à 5) ?
- **Q2** : les jugent-ils exactes, et quelles erreurs relèvent-ils ?
- **Q3** : combien de minutes faut-il pour rendre une fiche utilisable ?

## 2. Population et recrutement

- **3 à 5 enseignants** (n visé : 5 ; minimum pour l'analyse d'accord : 3).
- Critères d'inclusion : enseigner (ou avoir enseigné) dans le supérieur une matière qui utilise des études de cas
  (gestion, qualité, production, génie industriel, management de projet) ; lire le français ou l'anglais.
- Critères d'exclusion : membres de l'équipe CaseForge ; personnes ayant participé à l'annotation ou à la relecture du
  corpus (elles connaissent les documents).
- Recrutement : invitation individuelle par l'équipe (ESPRIM et réseau des encadrants), sans rémunération. La liste
  des personnes contactées et leurs coordonnées **ne sont jamais versées au dépôt** ; on note seulement le nombre de
  personnes contactées, ayant accepté, ayant terminé.
- Biais connu : enseignants proches de l'équipe, possiblement bienveillants (voir § 9).

## 3. Matériel : les fiches

- **Système évalué** : le pipeline CaseForge au palier Gold, dans la configuration figée au tag `palier-gold`, comme
  un enseignant l'obtiendrait : texte brut → entités (règles B3) → type de passage (e5, Lot C) → anonymisation Gold
  (`union_fichier`, Lot B) → fiche par gabarit v2 (Lot D). Aucun réglage n'est fait pour l'étude.
- **Documents sources** : les 21 documents du **dev** (`data/final/documents_dev.jsonl`), lus sans modification.
  Le test gelé n'est pas utilisé (il a servi une fois, le 01/12, et ne sert plus) ; le train a servi à construire
  les règles et les modèles.
- **Sélection reproductible, sans choix à la main** : `python scripts/lot_c/select_fiches.py` tire **5 documents**
  avec la graine fixe **2026** : 2 en français, 2 en anglais, 1 en arabe (tirage aléatoire simple à l'intérieur de
  chaque langue, documents synthétiques et textes libres confondus). La liste tirée, la graine et l'empreinte SHA-256
  du fichier source sont écrites dans `docs/lot_c_etude_utilite/fiches/selection.json`.
- **Contrôle de fuite** : le script vérifie qu'aucune entité sensible du gold (ORG, PERSONNE, SITE, DONNEE_SENSIBLE)
  n'apparaît dans la fiche. Une fiche qui fuit est quand même montrée (on évalue le système tel quel) mais le constat
  est consigné dans `selection.json` et dans le rapport.
- **Ce que voit l'enseignant**, pour chaque fiche (un fichier Markdown, `docs/lot_c_etude_utilite/fiches/F1.md` à
  `F5.md`) : le document source **anonymisé** (texte de référence du Lot A), puis la fiche générée (titre, contexte,
  objectifs, données, contraintes, consignes, livrables, critères d'évaluation). L'identifiant du document et la
  langue de sortie sont indiqués ; aucune information sur le score automatique n'est donnée.
- Ordre de présentation : F1 à F5 dans l'ordre du tirage pour tous (pas de contrebalancement, n trop petit) ; limite
  déclarée (effet de fatigue sur F5).

## 4. Déroulé (environ 25 minutes par enseignant)

1. (2 min) Lecture de la notice et **consentement** (section 1 du formulaire). Sans consentement, le formulaire
   s'arrête.
2. (1 min) Profil anonyme : discipline enseignée, années d'expérience (classes), usage habituel d'études de cas.
3. (5 × ~4 min) Pour chaque fiche F1 à F5 :
   - lire le document source puis la fiche ;
   - **noter l'heure de début** (affichée par le formulaire, ou chronomètre du téléphone) ;
   - corriger mentalement ou sur papier la fiche jusqu'à ce qu'elle soit utilisable en classe, puis **noter l'heure
     de fin** ; reporter le **temps de correction en minutes** (0 si aucune correction n'est nécessaire) ;
   - répondre aux questions d'utilité, d'exactitude, aux erreurs relevées et au commentaire libre.
   - Une fiche dans une langue que l'enseignant ne lit pas est marquée « je ne lis pas cette langue » et n'est pas
     notée (elle est exclue de l'analyse de cette fiche, pas de l'enseignant).
4. (2 min) Questions finales : utilité globale de l'outil, commentaire libre.

Consignes données : évaluer la fiche **telle qu'elle est**, pour une séance réelle ; ne pas chercher à deviner le
système ; il n'y a pas de bonne réponse ; l'étude porte sur l'outil, pas sur l'enseignant.

## 5. Échelles

| Mesure | Question (texte exact dans `questionnaire.md`) | Échelle |
|---|---|---|
| Utilité | « Cette fiche me serait utile pour préparer une séance d'étude de cas. » | Likert 1 à 5 (1 = pas du tout d'accord, 5 = tout à fait d'accord) |
| Exactitude | « Le contenu de la fiche est fidèle au document source (pas d'erreur ni d'invention). » | Likert 1 à 5 |
| Erreurs relevées | Cases à cocher : information inventée ; information fausse ; information importante oubliée ; mauvaise rubrique ; langue ou formulation incorrecte ; donnée sensible visible ; autre | choix multiples + texte |
| Temps de correction | « Combien de minutes vous a-t-il fallu pour rendre cette fiche utilisable ? » | nombre de minutes (0 à 60) |
| Commentaire | « Qu'est-ce qui manque ou serait à changer ? » | texte libre, facultatif |

## 6. Consentement, anonymisation, retrait, conservation

- **Consentement éclairé** : texte exact dans `questionnaire.md` (but de l'étude, durée, caractère volontaire, données
  recueillies, usage dans un rapport de projet étudiant, droit de retrait). Une réponse sans la case « J'accepte »
  est **exclue de l'analyse** par le script, sans exception.
- **Anonymisation** : le formulaire ne demande ni nom ni e-mail (option « collecter les adresses e-mail » désactivée).
  Chaque participant reçoit un **identifiant anonyme E1, E2…** attribué par ordre d'arrivée ; il le saisit lui-même
  (pour pouvoir se retirer) et aucune table de correspondance identifiant ↔ personne n'est conservée dans le dépôt.
  Les commentaires libres sont relus avant citation : toute information identifiante (nom, établissement précis) est
  retirée.
- **Droit de retrait** : jusqu'au 13/12/2026 (gel de l'analyse), sur simple message indiquant son identifiant ; ses
  lignes sont alors supprimées du CSV et l'analyse est relancée. Le retrait est consigné (nombre seulement).
- **Conservation** : l'export CSV brut est gardé **hors Git** (`data/lot_c/*.csv`, ignoré par `.gitignore`) sur le
  poste du responsable, puis supprimé six mois après la soutenance. Seuls les agrégats (tableau, graphique) et des
  extraits anonymisés de commentaires entrent dans le dépôt et le rapport.

## 7. Analyse prévue (fixée avant la collecte)

Script : `python scripts/lot_c/analyze_responses.py <export.csv>`. Il refuse de tourner sans au moins une réponse
consentie et n'utilise jamais la fixture de test.

1. **Filtrage** : lignes sans consentement exclues ; fiches marquées « je ne lis pas cette langue » exclues de la
   fiche concernée. Effectifs rapportés à chaque étape (reçues, consenties, analysées).
2. **Descriptif** par critère (utilité, exactitude, temps), globalement et par fiche : n, **moyenne ± écart-type**,
   **médiane** et étendue (min-max). Les scores Likert sont ordinaux : la médiane est la statistique principale, la
   moyenne est donnée pour comparaison.
3. **Erreurs relevées** : nombre de fiches où chaque type d'erreur est coché, et pourcentage.
4. **Accord inter-évaluateurs**, seulement si **n ≥ 3 évaluateurs** : **alpha de Krippendorff ordinal** sur
   l'utilité et sur l'exactitude (matrice évaluateurs × fiches, valeurs manquantes autorisées). Interprétation
   indicative : α ≥ 0,667 accord acceptable, α < 0,667 accord faible ; avec 5 fiches, l'estimation est très
   instable et ne sert qu'à décrire.
5. **Graphique** : distribution des notes d'utilité et d'exactitude par fiche (points par évaluateur + médiane).
6. **Synthèse qualitative** des commentaires : lecture de tous les commentaires, regroupement en thèmes (manques,
   erreurs, points forts, suggestions), nombre d'enseignants par thème, une citation anonymisée par thème au plus.
7. Aucun test de significativité (n trop petit, pas de comparaison prévue). Aucun résultat n'est inventé ou
   extrapolé : si n < 3, on ne rapporte que les réponses individuelles, sans accord.

## 8. Calendrier

- 06/12 : protocole, questionnaire, sélection des fiches (ce dépôt).
- 07/12 au 12/12 : collecte (formulaire en ligne).
- 13/12 : gel de la collecte, analyse, section du rapport (version A ou B, `section_rapport.md`).

## 9. Limites connues

- **Petit échantillon** (3 à 5 enseignants, 5 fiches) : résultats descriptifs seulement, intervalles très larges,
  accord peu fiable.
- **Biais de sélection** : enseignants volontaires et proches de l'équipe, plutôt favorables ; documents du dev,
  majoritairement synthétiques (18 / 21), pas de documents réels de partenaires.
- **Pas de groupe contrôle** : pas de comparaison avec une fiche écrite par un humain ou une autre méthode ; on ne peut
  pas dire si CaseForge fait gagner du temps, seulement combien de temps la correction demande.
- **Temps auto-déclaré** : mesuré par l'enseignant lui-même, sans contrôle.
- **Langues** : une seule fiche en arabe ; un enseignant qui ne lit pas l'arabe ne la note pas.
- **Ordre fixe** des fiches : effet de fatigue ou d'apprentissage possible.
