# Questionnaire · Étude d'utilité des fiches CaseForge (Lot C, Platinum)

Texte exact à copier dans un Google Form (ou à créer automatiquement avec `create_form.gs`, même dossier).
**Les titres des questions servent de noms de colonnes dans l'export CSV** et sont lus tels quels par
`scripts/lot_c/analyze_responses.py` : ne pas les modifier sans mettre à jour le script.

Réglages du formulaire :
- **Ne pas collecter les adresses e-mail** (Paramètres → Réponses → Collecter les adresses e-mail : désactivé).
- Ne pas limiter à une réponse par compte (cela exigerait une connexion Google et donc une identité).
- Langue du formulaire : français.
- Liens vers les fiches : `docs/lot_c_etude_utilite/fiches/F1.md` à `F5.md` (lien GitHub de la branche, ou PDF imprimé
  depuis ces fichiers et partagé en lecture seule).

---

## Section 1 · Information et consentement

**Titre du formulaire** : Étude d'utilité des fiches pédagogiques CaseForge

**Description (texte de la notice, à afficher en entier)** :

> Bonjour, et merci de votre intérêt.
>
> CaseForge est un projet étudiant (ESPRIM, cours de traitement automatique des langues, 2026-2027) qui produit
> automatiquement des fiches d'étude de cas à partir de documents industriels anonymisés. Nous voulons savoir si ces
> fiches seraient utiles à un enseignant, si elles sont exactes, et combien de temps il faudrait pour les corriger.
>
> **Ce qu'on vous demande** : lire 5 courts documents et la fiche produite pour chacun, puis répondre à quelques
> questions. Durée : environ 25 minutes.
>
> **Données recueillies** : vos notes, le temps de correction que vous estimez, vos commentaires, et un profil
> général (discipline, années d'enseignement). **Aucun nom ni adresse e-mail n'est demandé.** Vous choisissez un
> identifiant anonyme (E1, E2…) qui vous est communiqué par l'équipe ; il ne sert qu'à exercer votre droit de retrait.
>
> **Usage** : les réponses sont analysées de façon agrégée (moyennes, médianes) dans le rapport du projet et lors de
> la soutenance. Des extraits de commentaires peuvent être cités, sans aucune information permettant de vous
> identifier.
>
> **Participation volontaire et droit de retrait** : vous pouvez arrêter à tout moment sans justification. Jusqu'au
> 13/12/2026, vous pouvez demander la suppression de vos réponses en envoyant votre identifiant à l'équipe.
>
> **Conservation** : les réponses brutes sont conservées sur le poste du responsable de l'étude, jamais publiées, et
> supprimées six mois après la soutenance.
>
> Responsable de l'étude : Lot C du projet CaseForge (contact transmis avec l'invitation).

**Question 1 · Consentement** (choix unique, obligatoire)
- Titre : `Consentement`
- Choix :
  - `J'accepte de participer` → continuer vers la section 2
  - `Je refuse` → envoyer le formulaire (fin)

## Section 2 · Identifiant et profil (anonyme), atteinte seulement après accord

**Question 2 · Identifiant anonyme** (réponse courte, obligatoire)
- Titre : `Identifiant anonyme`
- Aide : « L'identifiant communiqué par l'équipe, par exemple E3. N'écrivez pas votre nom. »
- Validation : expression régulière `^E[1-9][0-9]?$`, message « Format attendu : E suivi d'un nombre (E1, E2…) ».

**Question 3** (choix unique, obligatoire)
- Titre : `Discipline enseignée`
- Choix : `Gestion ou management` · `Qualité ou production` · `Génie industriel` · `Informatique` · `Autre`

**Question 4** (choix unique, obligatoire)
- Titre : `Années d'enseignement`
- Choix : `Moins de 3 ans` · `3 à 10 ans` · `Plus de 10 ans`

**Question 5** (choix unique, obligatoire)
- Titre : `Usage des études de cas`
- Choix : `Jamais` · `Parfois` · `Souvent`

## Sections 3 à 7 · Fiches F1 à F5

Une section par fiche, identique, avec `k` = 1 à 5. **Description de la section** :

> Ouvrez la fiche Fk (lien ci-dessous). Lisez d'abord le document source, puis la fiche produite par CaseForge.
> Notez l'heure, corrigez la fiche (sur papier ou mentalement) jusqu'à ce qu'elle soit utilisable pour une séance,
> puis notez l'heure de fin. Évaluez la fiche telle qu'elle est : il n'y a pas de bonne réponse.
> Lien : [Fk]

**Question k.1** (choix unique, obligatoire)
- Titre : `Fk · Langue`
- Choix : `Je lis cette langue` · `Je ne lis pas cette langue`
- (Si « Je ne lis pas cette langue », laisser les questions suivantes vides : elles ne sont pas obligatoires.)

**Question k.2** (échelle linéaire 1 à 5)
- Titre : `Fk · Utilité`
- Texte d'aide : « Cette fiche me serait utile pour préparer une séance d'étude de cas. »
- Libellés : 1 = `Pas du tout d'accord`, 5 = `Tout à fait d'accord`

**Question k.3** (échelle linéaire 1 à 5)
- Titre : `Fk · Exactitude`
- Texte d'aide : « Le contenu de la fiche est fidèle au document source (pas d'erreur ni d'invention). »
- Libellés : 1 = `Pas du tout d'accord`, 5 = `Tout à fait d'accord`

**Question k.4** (cases à cocher, facultative)
- Titre : `Fk · Erreurs relevées`
- Choix (sans virgule, l'export les sépare par des virgules) :
  - `Information inventée`
  - `Information fausse`
  - `Information importante oubliée`
  - `Mauvaise rubrique`
  - `Langue ou formulation incorrecte`
  - `Donnée sensible visible`
  - `Aucune erreur`
  - option « Autre » activée (texte libre)

**Question k.5** (réponse courte, nombre)
- Titre : `Fk · Temps de correction (minutes)`
- Aide : « Minutes passées à corriger la fiche jusqu'à ce qu'elle soit utilisable (0 si aucune correction). »
- Validation : nombre entier entre 0 et 60.

**Question k.6** (paragraphe, facultatif)
- Titre : `Fk · Commentaire`
- Aide : « Qu'est-ce qui manque ou serait à changer ? N'indiquez aucun nom de personne ni d'établissement. »

## Section 8 · Pour finir

**Question 36** (échelle linéaire 1 à 5, facultative)
- Titre : `Utilité globale`
- Texte d'aide : « Un outil comme CaseForge me ferait gagner du temps pour préparer des études de cas. »
- Libellés : 1 = `Pas du tout d'accord`, 5 = `Tout à fait d'accord`

**Question 37** (paragraphe, facultatif)
- Titre : `Commentaire final`
- Aide : « Toute remarque sur les fiches ou sur l'outil. N'indiquez aucune information personnelle. »

**Message de confirmation** : « Merci ! Vos réponses ont été enregistrées. Pour vous retirer de l'étude avant le
13/12/2026, envoyez votre identifiant à l'équipe. »

---

## Création automatique (optionnelle)

`docs/lot_c_etude_utilite/create_form.gs` crée ce formulaire à l'identique :
1. ouvrir <https://script.google.com>, « Nouveau projet » ;
2. coller le contenu du fichier (`LIEN_FICHES` pointe déjà vers les fiches de la branche `lot-c-platinum`, dépôt public) ;
3. exécuter `creerFormulaire`, autoriser l'accès à Google Forms ;
4. l'adresse du formulaire (à envoyer) et celle de l'édition s'affichent dans le journal d'exécution ;
5. vérifier dans les paramètres que la collecte des adresses e-mail est bien désactivée.

Export des réponses : onglet « Réponses » → « Télécharger les réponses (.csv) » → enregistrer sous
`data/lot_c/reponses_brutes.csv` (dossier ignoré par Git).
