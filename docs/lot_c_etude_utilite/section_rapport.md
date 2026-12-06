# Section du rapport · Lot C (Ghayth) · Étude d'utilité auprès d'enseignants (Platinum)

Version retenue le 06/12/2026 : **version B, étude non réalisée** (aucun enseignant disponible). La version A (squelette
à remplir après analyse) reste dans l'historique Git (commit `efc8387`) si l'étude est menée plus tard. À placer dans
la partie « Limites et perspectives » du rapport.

---

### Étude d'utilité auprès d'enseignants : non réalisée

**Étude d'utilité non réalisée, faute d'enseignants disponibles ; protocole prêt (voir annexe).**

Les mesures du projet sont automatiques : la fiche par gabarit obtient une F1 des éléments de 0,88 sur le test gelé
(0,93 au dev), et le pipeline Silver 0,73 (`reports/final_eval_test.md`). Elles indiquent si une fiche ressemble à
une référence, pas si un enseignant la jugerait utile, exacte, ni combien de temps il passerait à la corriger. Le
palier Platinum prévoyait de mesurer ces trois points auprès de 3 à 5 enseignants hors de l'équipe. Aucun enseignant
disponible n'a pu être identifié dans les délais du projet : aucune invitation n'a été envoyée et aucune réponse n'a
été recueillie.

Nous ne rapportons donc **aucun résultat** d'utilité perçue, et nous ne présentons pas les scores automatiques comme
une mesure d'utilité. C'est une limite du travail : **la valeur pédagogique des fiches n'est pas démontrée.**

**Ce qui est prêt et peut être lancé tel quel** (annexe, dossier `docs/lot_c_etude_utilite/`) :
- un protocole écrit avant toute collecte (`protocole.md`) : population, critères d'inclusion, déroulé de 25 minutes,
  échelles (utilité et exactitude de 1 à 5, erreurs relevées, temps de correction), consentement, anonymisation,
  droit de retrait, conservation, analyse prévue, limites ;
- le questionnaire et le texte de consentement, prêts pour Google Forms, un script qui crée le formulaire sans
  collecter d'adresses e-mail, et les messages d'invitation (`questionnaire.md`, `create_form.gs`, `invitation.md`) ;
- 5 fiches tirées de façon reproductible dans le dev (graine 2026 ; 2 fr, 2 en, 1 ar ;
  `scripts/lot_c/select_fiches.py`), produites par le pipeline Gold sans réglage ; aucune entité sensible détectée
  dans les fiches ;
- le script d'analyse (`scripts/lot_c/analyze_responses.py`) : consentement obligatoire, médiane, moyenne ±
  écart-type, erreurs relevées, alpha de Krippendorff ordinal à partir de 3 évaluateurs. Il est testé uniquement sur
  des données fictives clairement marquées et refuse de tourner sans réponse réelle.

**Perspectives.**
1. Mener l'étude telle quelle après la soutenance, avec 3 à 5 enseignants de l'ESPRIM (environ une semaine de
   collecte, 25 minutes par enseignant).
2. Ajouter un groupe contrôle : comparer la fiche CaseForge à une fiche écrite à la main pour le même document, afin
   de mesurer un vrai gain de temps.
3. Évaluer sur des documents réels de partenaires, anonymisés, plutôt que sur des documents surtout synthétiques
   (18 des 21 documents du dev).
