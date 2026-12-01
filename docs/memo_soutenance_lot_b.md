# Mémo de soutenance · Lot B (Ali)

À la soutenance (W14), « chaque membre répond sur son lot ». Les chiffres viennent de `docs/carte_modele_lotB.md`,
`results/lotb_gold/bilan_lotB_gold.md` et `reports/final_eval_test.md` (évaluation unique du 01/12/2026) ; aucun
chiffre n'est recalculé ici. Rédigé par Ons pour Ali, à sa demande, à partir de ses rapports : à relire par Ali.

## Déroulé en 3 minutes

1. **La tâche** : trouver les entités (9 étiquettes) et anonymiser les documents industriels (ORG, PERSONNE, SITE,
   DONNEE_SENSIBLE) avant que les autres lots s'en servent.
2. **Bronze** : règles B3 (regex, matchers, dépendances) et anonymiseur `union_seuil`, avec coréférence et balayage.
3. **Silver et Gold** : on ajoute les prédictions XLM-R du lot C aux règles (`union_fichier`) ; gel Gold le 24/11.
4. **Le résultat** : fuite au dev 6,6 % → 2,5 % → **1,3 %** ; sur le test gelé, **5,1 %** contre 12,1 % pour le Bronze.
5. **Les audits** : ré-identification (N1 à N4), robustesse, tunisien : trois résultats négatifs, rapportés tels quels.
6. **Les limites**, chiffrées : textes libres, données sensibles chiffrées, arabe abrégé, tunisien.

## Les chiffres à retenir

1. Fuite au dev : Bronze `union_seuil` 6,6 % → Silver 2,5 % → **Gold 1,3 ± 0,2 %** (3 graines), sur-masquage 9,2 %.
2. Bout en bout dans le pipeline (dev) : fuite 6,6 → **0,9 %** (écart −5,6 pt [−9,7 ; −2,6]).
3. **Test gelé** : fuite Gold **5,1 %** [2,2 ; 9,1] contre 12,1 % [7,0 ; 18,3] pour `union_seuil` ; B3 **0,675**.
4. Sur le test, la fuite Gold tombe à **0,0 %** pour PERSONNE et **1,9 %** pour ORG, mais reste à **13,8 %** pour
   DONNEE_SENSIBLE et **20,7 %** sur les textes libres (12 des 13 fuites).
5. Ré-identification : la fiche reste identifiable au niveau N3 pour **21 / 21** documents ; la généralisation coûtait
   3,7 points de fiche, au-delà du seuil de 3 fixé d'avance : refusée.
6. Tunisien (après le gel) : fuite `union_seuil` **43,6 %** [37,3 ; 49,7], dont **90 %** pour les noms de personne.

## Questions probables

**Pourquoi des règles en plus de XLM-R ?** Parce qu'une entité manquée est une fuite : on prend l'union des deux. Les
règles attrapent les formes régulières (téléphones, e-mails, montants, numéros de lot), XLM-R les noms variés. Le
Bronze seul fuit à 6,6 % au dev ; avec XLM-R, 2,5 % (Silver), puis 1,3 % avec le modèle v4 (Gold).

**Pourquoi le test est-il moins bon que le dev ?** Nous l'avions écrit avant la mesure : le dev a servi à choisir les
familles d'erreurs à corriger (B6c à B6f), il est donc optimiste. Le test le confirme : 5,1 % au lieu de 0,9 % pour le
Gold, 12,1 % au lieu de 6,6 % pour le Bronze. Il contient aussi beaucoup plus de textes libres, où l'anonymisation est
la plus faible.

**Le Gold bat-il vraiment le Bronze sur le test ?** Dans le sens prévu, nettement : 5,1 % contre 12,1 %, 2,4 fois
moins de fuites. Mais le rapport donne les intervalles de chaque système, qui se recouvrent, et pas celui de l'écart
apparié : l'hypothèse H2 n'est donc pas démontrée statistiquement. Nous ne la présentons pas comme prouvée.

**Que fuit-il encore ?** Surtout des DONNEE_SENSIBLE (13,8 % sur le test : montants, lots, contrats) et les textes
libres (20,7 %). Les noms de personne et d'organisation sont presque tous masqués (0,0 % et 1,9 %).

**Peut-on ré-identifier une entreprise malgré l'anonymisation ?** Oui, et nous l'avons mesuré (G5) : avec le secteur,
le produit et l'équipement (N3), 21 documents sur 21 restent identifiables. La généralisation des produits et
équipements ramenait le texte à 12,7 %, mais coûtait 3,7 points à la fiche du lot D, au-delà du seuil de 3 fixé
avant la mesure : nous l'avons refusée, et c'est un résultat négatif assumé.

**Et les documents abrégés ou en tunisien ?** Deux faiblesses mesurées. Avec abréviations, `union_seuil` passe en
arabe de 5,8 à 26,1 % de fuite (déclencheurs abrégés « ش. », « م.ص »). Sur 60 passages tunisiens rédigés pour
l'évaluation (kappa 0,636), la fuite est de 43,6 %, dont 90 % pour les noms avec titre (« Si », « سي ») : aucune règle
ne les connaît, et nous ne les avons pas réglées sur ce jeu, réservé à l'évaluation.

**Comment savez-vous que le test n'a pas été lu ?** Un garde-fou (`tests/test_test_gele.py`) refuse toute mention d'un
fichier du test hors du seul script autorisé ; le lot B l'a étendu aux chemins construits (G3). L'évaluation a été
faite une fois, le 01/12, après un pré-enregistrement.

**Comment avez-vous utilisé l'IA ?** Un assistant IA a aidé à écrire le code et les rapports (déclaré dans la carte) ;
les chiffres viennent de l'exécution des scripts ; les annotations du jeu tunisien sont humaines (Ali, Boutheina).

**Qu'est-ce que vous referiez autrement ?** Mettre au point les règles sur le train seul, sans partir des erreurs du
dev ; traiter les DONNEE_SENSIBLE chiffrées et les abréviations arabes plus tôt ; prévoir dès le départ les noms
tunisiens avec titre.

**Et si on ne sait pas ?** « Le dev n'a que 21 documents, dont 3 textes libres ; c'est pourquoi le chiffre de
référence est celui du test : 5,1 % de fuite. »

## Limitations (5 dimensions)

1. **Données** : corpus simulé (gabarits et textes rédigés par LLM), aucune donnée de partenaire ; dev de 21 documents
   dont 3 textes libres ; jeu tunisien de 60 passages rédigés par une seule personne, kappa 0,636, arbitré par Ali seul.
2. **Méthode** : corrections B6c à B6f choisies à partir d'erreurs vues au dev (dev optimiste, confirmé par le test) ;
   anonymisation gelée sur XLM-R v4, alors que le lot C a ensuite retenu v4.1 (non mesuré en anonymisation).
3. **Évaluation** : fuite au caractère ; sur le test, pas d'intervalle apparié de l'écart Gold contre Bronze ; textes
   libres mal estimés au dev ; robustesse du système gelé non mesurée (prédictions perturbées absentes).
4. **Robustesse et généralisation** : abréviations arabes (fuite 26,1 % pour `union_seuil`), tunisien (43,6 %), textes
   libres (20,7 % au test) ; un texte tapé dans Studio garde le Bronze (`union_seuil`).
5. **Éthique et sécurité** : l'anonymisation réduit le risque sans l'annuler ; documents ré-identifiables au niveau N3
   (21 / 21) et N4 ; **relecture humaine obligatoire** avant toute diffusion.
