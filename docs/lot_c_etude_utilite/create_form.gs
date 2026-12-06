/**
 * Lot C Platinum · création automatique du Google Form de l'étude d'utilité (optionnelle).
 * Le texte et les titres reprennent exactement docs/lot_c_etude_utilite/questionnaire.md : les titres des questions
 * sont les noms de colonnes lus par scripts/lot_c/analyze_responses.py.
 *
 * Usage : script.google.com → Nouveau projet → coller ce fichier → renseigner LIEN_FICHES → exécuter creerFormulaire.
 * Le formulaire ne collecte aucune adresse e-mail.
 */

var NB_FICHES = 5;
var LIEN_FICHES = "https://github.com/onsalouini/fardi-caseforge/blob/lot-c-platinum/docs/lot_c_etude_utilite/fiches/";
var ACCORD = "J'accepte de participer";
var LIKERT_BAS = "Pas du tout d'accord";
var LIKERT_HAUT = "Tout à fait d'accord";

var NOTICE = [
  "Bonjour, et merci de votre intérêt.",
  "",
  "CaseForge est un projet étudiant (ESPRIM, cours de traitement automatique des langues, 2026-2027) qui produit " +
    "automatiquement des fiches d'étude de cas à partir de documents industriels anonymisés. Nous voulons savoir si " +
    "ces fiches seraient utiles à un enseignant, si elles sont exactes, et combien de temps il faudrait pour les " +
    "corriger.",
  "",
  "Ce qu'on vous demande : lire 5 courts documents et la fiche produite pour chacun, puis répondre à quelques " +
    "questions. Durée : environ 25 minutes.",
  "",
  "Données recueillies : vos notes, le temps de correction que vous estimez, vos commentaires, et un profil général " +
    "(discipline, années d'enseignement). Aucun nom ni adresse e-mail n'est demandé. Vous choisissez un identifiant " +
    "anonyme (E1, E2…) qui vous est communiqué par l'équipe ; il ne sert qu'à exercer votre droit de retrait.",
  "",
  "Usage : les réponses sont analysées de façon agrégée (moyennes, médianes) dans le rapport du projet et lors de la " +
    "soutenance. Des extraits de commentaires peuvent être cités, sans aucune information permettant de vous " +
    "identifier.",
  "",
  "Participation volontaire et droit de retrait : vous pouvez arrêter à tout moment sans justification. Jusqu'au " +
    "13/12/2026, vous pouvez demander la suppression de vos réponses en envoyant votre identifiant à l'équipe.",
  "",
  "Conservation : les réponses brutes sont conservées sur le poste du responsable de l'étude, jamais publiées, et " +
    "supprimées six mois après la soutenance.",
  "",
  "Responsable de l'étude : Lot C du projet CaseForge (contact transmis avec l'invitation)."
].join("\n");

var ERREURS = [
  "Information inventée",
  "Information fausse",
  "Information importante oubliée",
  "Mauvaise rubrique",
  "Langue ou formulation incorrecte",
  "Donnée sensible visible",
  "Aucune erreur"
];

function likert_(form, titre, aide, obligatoire) {
  form.addScaleItem()
    .setTitle(titre)
    .setHelpText(aide)
    .setBounds(1, 5)
    .setLabels(LIKERT_BAS, LIKERT_HAUT)
    .setRequired(obligatoire);
}

function choixUnique_(form, titre, choix) {
  var item = form.addMultipleChoiceItem().setTitle(titre).setRequired(true);
  item.setChoices(choix.map(function (c) { return item.createChoice(c); }));
}

function creerFormulaire() {
  var form = FormApp.create("Étude d'utilité des fiches pédagogiques CaseForge");
  form.setDescription(NOTICE);
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setProgressBar(true);
  form.setConfirmationMessage(
    "Merci ! Vos réponses ont été enregistrées. Pour vous retirer de l'étude avant le 13/12/2026, envoyez votre " +
      "identifiant à l'équipe."
  );

  // Section 1 · consentement (refus = fin du formulaire)
  var consentement = form.addMultipleChoiceItem().setTitle("Consentement").setRequired(true);

  // Section 2 · identifiant et profil (atteinte seulement après accord)
  var profil = form.addPageBreakItem().setTitle("Identifiant et profil (anonyme)");
  consentement.setChoices([
    consentement.createChoice(ACCORD, profil),
    consentement.createChoice("Je refuse", FormApp.PageNavigationType.SUBMIT)
  ]);
  var identifiant = form.addTextItem()
    .setTitle("Identifiant anonyme")
    .setHelpText("L'identifiant communiqué par l'équipe, par exemple E3. N'écrivez pas votre nom.")
    .setRequired(true);
  identifiant.setValidation(
    FormApp.createTextValidation()
      .setHelpText("Format attendu : E suivi d'un nombre (E1, E2…)")
      .requireTextMatchesPattern("^E[1-9][0-9]?$")
      .build()
  );

  choixUnique_(form, "Discipline enseignée",
    ["Gestion ou management", "Qualité ou production", "Génie industriel", "Informatique", "Autre"]);
  choixUnique_(form, "Années d'enseignement", ["Moins de 3 ans", "3 à 10 ans", "Plus de 10 ans"]);
  choixUnique_(form, "Usage des études de cas", ["Jamais", "Parfois", "Souvent"]);

  // Sections 3 à 7 · une par fiche
  for (var k = 1; k <= NB_FICHES; k++) {
    var f = "F" + k;
    form.addPageBreakItem()
      .setTitle("Fiche " + f)
      .setHelpText(
        "Ouvrez la fiche " + f + " (" + LIEN_FICHES + f + ".md). Lisez d'abord le document source, puis la fiche " +
          "produite par CaseForge. Notez l'heure, corrigez la fiche (sur papier ou mentalement) jusqu'à ce qu'elle " +
          "soit utilisable pour une séance, puis notez l'heure de fin. Évaluez la fiche telle qu'elle est : il n'y a " +
          "pas de bonne réponse."
      );
    choixUnique_(form, f + " · Langue", ["Je lis cette langue", "Je ne lis pas cette langue"]);
    likert_(form, f + " · Utilité",
      "Cette fiche me serait utile pour préparer une séance d'étude de cas.", false);
    likert_(form, f + " · Exactitude",
      "Le contenu de la fiche est fidèle au document source (pas d'erreur ni d'invention).", false);
    var erreurs = form.addCheckboxItem().setTitle(f + " · Erreurs relevées").showOtherOption(true);
    erreurs.setChoices(ERREURS.map(function (c) { return erreurs.createChoice(c); }));
    var temps = form.addTextItem()
      .setTitle(f + " · Temps de correction (minutes)")
      .setHelpText("Minutes passées à corriger la fiche jusqu'à ce qu'elle soit utilisable (0 si aucune correction).");
    temps.setValidation(
      FormApp.createTextValidation()
        .setHelpText("Un nombre entier de minutes entre 0 et 60.")
        .requireNumberBetween(0, 60)
        .build()
    );
    form.addParagraphTextItem()
      .setTitle(f + " · Commentaire")
      .setHelpText("Qu'est-ce qui manque ou serait à changer ? N'indiquez aucun nom de personne ni d'établissement.");
  }

  // Section 8 · fin
  form.addPageBreakItem().setTitle("Pour finir");
  likert_(form, "Utilité globale",
    "Un outil comme CaseForge me ferait gagner du temps pour préparer des études de cas.", false);
  form.addParagraphTextItem()
    .setTitle("Commentaire final")
    .setHelpText("Toute remarque sur les fiches ou sur l'outil. N'indiquez aucune information personnelle.");

  Logger.log("Formulaire à envoyer : " + form.getPublishedUrl());
  Logger.log("Édition : " + form.getEditUrl());
}
