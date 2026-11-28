# Feuille d'arbitrage, jeu tunisien : ali (Ali / Boutheina)

Lot B Gold, G2, complément après le gel. Préparée le 28/11/2026 pour l'**arbitrage humain** par Ali et Boutheina. Cette feuille **ne décide aucune étiquette** et ne produit pas de gold : elle classe les désaccords et cite la règle du guide qui s'applique. Le fichier à corriger à la main est `data/lotb/tunisien/gold/ali.txt` (copie exacte de `double/ali.txt`, seule la ligne `@annotateur` change).

Entrées : `data/lotb/tunisien/double/ali.txt` (A = Ali) et `double/boutheina.txt` (B = Boutheina), annotées à l'aveugle ; rapport d'accord `results/lotb_gold/g2/accord_tunisien_ali.md` (kappa 0,636, cible 0,70) ; `docs/guide_annotation_v2.md` et `docs/guide_tunisien.md`.

## Méthode

- **Un désaccord** = un groupe de spans en désaccord (présents chez A seulement ou chez B seulement, d'après `accord_tunisien_ali.md`) qui se chevauchent, dans un passage. Un span sans chevauchement avec l'autre annotateur forme un désaccord à lui seul. On obtient **230 désaccords** sur les 60 passages.
- Chaque désaccord est rangé dans **une seule** catégorie, celle de la différence principale ; une différence secondaire est signalée dans la colonne « note » (description seulement, sans préférence).
- Les spans sont donnés après le rognage de la ponctuation de bordure (`trim_span`), comme dans le rapport d'accord.
- Documents jumeaux : `tun_ali_01` (arabizi) ↔ `tun_ali_02` (arabe), `_03` ↔ `_04`, etc., passage pour passage. Un même désaccord revient souvent dans les deux écritures.
- Colonne « décision » vide : à remplir par Ali et Boutheina, puis à reporter à la main dans `gold/ali.txt`.

## Décompte par catégorie

| catégorie | désaccords | arabizi | arabe |
|---|---|---|---|
| Article inclus | 1 | 1 | 0 |
| Fonction seule en PERSONNE (ou ajoutée au nom) | 12 | 6 | 6 |
| Mot générique en ORG / SITE | 28 | 14 | 14 |
| Date (ou échéance) annotée | 15 | 8 | 7 |
| Prix en INDICATEUR au lieu de DONNEE_SENSIBLE | 12 | 6 | 6 |
| Mot « lot / contrat » inclus ou non (et « matricule ») | 19 | 9 | 10 |
| Quantité en PRODUIT | 4 | 2 | 2 |
| Valeur séparée de son indicateur | 33 | 14 | 19 |
| Contrainte coupée | 14 | 7 | 7 |
| ORG / SITE confondus | 1 | 1 | 0 |
| Entité présente chez un seul annotateur | 72 | 33 | 39 |
| Autre | 19 | 7 | 12 |
| **total** | **230** | **108** | **122** |

## Article inclus (1)

Règle du guide :

- Guide v2, section 4, **cas 10** (Arabe) : « ne pas inclure les proclitiques collés au nom (« لشركة النسيج » → annoter « شركة النسيج » sans le « ل » ; « بمدينة صفاقس » → « صفاقس »). »
- Guide tunisien, section 1, **précision 1** (à valider en réunion) : « on n'inclut ni l'article ni les proclitiques, collés ou non : « el », « l- », « il », « fil », « lel » en arabizi ; « ال » reste dans le nom arabe (« المنستير »), mais « في », « ل », « ب » collés restent hors du span (guide v2, cas 10). »

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D001 | tun_ali_01_p000 | arabizi | « machine ta3 el injection » EQUIPEMENT | « el machine ta3 el injection » EQUIPEMENT | « el » inclus par B seulement | version Ali |

## Fonction seule en PERSONNE (ou ajoutée au nom) (12)

Règle du guide :

- Guide v2, section 2, ligne PERSONNE, colonne « Ne pas annoter » : « La fonction seule : « le responsable qualité », « مسؤول الصيانة » ».
- Guide v2, section 4, **cas 2** (Personne + fonction) : « « M. Karim B., responsable qualité » → annoter seulement « M. Karim B. ». »
- Guide v2, section 6, ligne « Mots génériques » : « « partenaire », « المؤسسة », « Quality Dept. », « مسؤول الصيانة » annotés » → « Non annotés ».

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D016 | tun_ali_01_p004 | arabizi | — | « el chef » PERSONNE |  | ne pas annoter |
| D031 | tun_ali_02_p003 | arabe | « علي الطرابلسي » PERSONNE | « التقني علي الطرابلسي » PERSONNE |  | version Ali |
| D035 | tun_ali_02_p004 | arabe | — | « الشاف » PERSONNE |  | ne pas annoter |
| D044 | tun_ali_03_p002 | arabizi | — | « el fournisseur » PERSONNE |  | ne pas annoter |
| D082 | tun_ali_05_p001 | arabizi | — | « el client » PERSONNE |  | ne pas annoter |
| D186 | tun_ali_10_p004 | arabe | — | « عامل » PERSONNE |  | ne pas annoter |
| D192 | tun_ali_11_p000 | arabizi | « Yassine » PERSONNE | « stagiaire Yassine » PERSONNE | fonction « stagiaire » incluse par B | version Ali |
| D200 | tun_ali_11_p002 | arabizi | — | « stagiaire » PERSONNE | B annote aussi « Yassine » à part (identique chez les deux) | ne pas annoter |
| D203 | tun_ali_11_p003 | arabizi | — | « stagiaire » PERSONNE |  | ne pas annoter |
| D211 | tun_ali_12_p000 | arabe | « ياسين » PERSONNE | « المتربّص ياسين » PERSONNE | fonction « المتربّص » incluse par B | version Ali |
| D219 | tun_ali_12_p002 | arabe | — | « المتربّص » PERSONNE | B annote aussi « ياسين » à part (identique chez les deux) | ne pas annoter |
| D223 | tun_ali_12_p003 | arabe | — | « المتربّص » PERSONNE |  | ne pas annoter |

## Mot générique en ORG / SITE (28)

Règle du guide :

- Guide v2, section 2, ligne ORG, colonne « Ne pas annoter » : « Mots génériques seuls : « l'entreprise », « le partenaire », « المؤسسة » ; un service interne (« Quality Dept. ») ». Exemple de la colonne « Exemples » : « Société Textiles du Cap Bon ».
- Guide v2, section 2, ligne SITE, colonne « Ne pas annoter » : « le mot générique qui suit (« site », « usine ») quand il n'appartient pas au nom ».
- Guide v2, section 6, lignes « Mots génériques » (→ « Non annotés ») et « Bordure des sites » (→ « Sans le mot générique »).
- Aucun cas limite numéroté de la section 4 ne porte sur ce point.

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D011 | tun_ali_01_p003 | arabizi | — | « atelier » SITE |  | ne pas annoter |
| D028 | tun_ali_02_p002 | arabe | — | « الحريف » ORG |  | ne pas annoter |
| D030 | tun_ali_02_p003 | arabe | — | « الأتولييه » SITE |  | ne pas annoter |
| D037 | tun_ali_03_p000 | arabizi | — | « fournisseur » ORG |  | ne pas annoter |
| D051 | tun_ali_03_p003 | arabizi | — | « el fournisseur » ORG |  | ne pas annoter |
| D057 | tun_ali_03_p004 | arabizi | — | « fournisseur » ORG |  | ne pas annoter |
| D058 | tun_ali_04_p000 | arabe | — | « المورّد » ORG |  | ne pas annoter |
| D065 | tun_ali_04_p002 | arabe | — | « المورّد » ORG |  | ne pas annoter |
| D071 | tun_ali_04_p003 | arabe | — | « المورّد » ORG |  | ne pas annoter |
| D078 | tun_ali_04_p004 | arabe | — | « المورّد » ORG |  | ne pas annoter |
| D087 | tun_ali_05_p002 | arabizi | « Sté Marché Tunis » ORG | « el client Sté Marché Tunis » ORG | B inclut « el client » | version Ali |
| D088 | tun_ali_05_p003 | arabizi | — | « service client » ORG |  | ne pas annoter |
| D092 | tun_ali_05_p004 | arabizi | « Sté Marché Tunis » ORG | « client Sté Marché Tunis » ORG | B inclut « client » | version Ali |
| D103 | tun_ali_06_p001 | arabe | — | « الحريف » ORG |  | ne pas annoter |
| D109 | tun_ali_06_p003 | arabe | — | « خدمة الحرفاء » ORG |  | ne pas annoter |
| D150 | tun_ali_09_p000 | arabizi | « Sté Mécanique Sousse » ORG | « Mécanique Sousse » ORG | B laisse « Sté » hors du span | version Ali |
| D153 | tun_ali_09_p000 | arabizi | — | « atelier » SITE |  | ne pas annoter |
| D155 | tun_ali_09_p001 | arabizi | — | « RH » ORG |  | ne pas annoter |
| D161 | tun_ali_09_p003 | arabizi | — | « atelier » SITE |  | ne pas annoter |
| D166 | tun_ali_09_p004 | arabizi | — | « atelier » SITE |  | ne pas annoter |
| D172 | tun_ali_10_p000 | arabe | — | « الأتولييه » SITE |  | ne pas annoter |
| D174 | tun_ali_10_p001 | arabe | — | « الموارد البشرية » ORG |  | ne pas annoter |
| D182 | tun_ali_10_p003 | arabe | — | « الأتولييه » SITE |  | ne pas annoter |
| D187 | tun_ali_10_p004 | arabe | — | « الأتولييه » SITE |  | ne pas annoter |
| D199 | tun_ali_11_p002 | arabizi | — | « laboratoire » SITE |  | ne pas annoter |
| D205 | tun_ali_11_p004 | arabizi | — | « labo » ORG |  | ne pas annoter |
| D218 | tun_ali_12_p002 | arabe | — | « مخبر » ORG |  | ne pas annoter |
| D226 | tun_ali_12_p004 | arabe | — | « المخبر » ORG |  | ne pas annoter |

## Date (ou échéance) annotée (15)

Règle du guide :

- Guide v2, section 4, **cas 5**, dernière phrase : « Une date n'est pas annotée. »
- Guide v2, section 2, ligne DONNEE_SENSIBLE, colonne « Ne pas annoter » : « … dates de constat … ».
- Pour les échéances (« 9bal … », « قبل … »), règle voisine : section 4, **cas 3** (« on annote toute la proposition, du sujet ou du verbe jusqu'à la valeur incluse, en un seul span »).

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D007 | tun_ali_01_p001 | arabizi | — | « 9bal el jom3a » CONTRAINTE |  | ne pas annoter |
| D025 | tun_ali_02_p001 | arabe | — | « قبل الجمعة » CONTRAINTE |  | ne pas annoter |
| D048 | tun_ali_03_p002 | arabizi | — | « 30/11 » CONTRAINTE |  | ne pas annoter |
| D121 | tun_ali_07_p000 | arabizi | — | « chhar novembre » CONTRAINTE |  | ne pas annoter |
| D123 | tun_ali_07_p001 | arabizi | — | « 9bal 15/12 » CONTRAINTE |  | ne pas annoter |
| D127 | tun_ali_07_p003 | arabizi | — | « audit 20/12 » CONTRAINTE |  | ne pas annoter |
| D133 | tun_ali_08_p000 | arabe | — | « شهر نوفمبر » CONTRAINTE |  | ne pas annoter |
| D137 | tun_ali_08_p001 | arabe | — | « 15/12 » CONTRAINTE |  | ne pas annoter |
| D144 | tun_ali_08_p003 | arabe | — | « 20/12 » CONTRAINTE |  | ne pas annoter |
| D157 | tun_ali_09_p001 | arabizi | — | « 10/12 » CONTRAINTE |  | ne pas annoter |
| D169 | tun_ali_09_p004 | arabizi | — | « el jom3a » CONTRAINTE |  | ne pas annoter |
| D177 | tun_ali_10_p001 | arabe | — | « 10/12 » CONTRAINTE |  | ne pas annoter |
| D191 | tun_ali_10_p004 | arabe | — | « قبل الجمعة » CONTRAINTE |  | ne pas annoter |
| D210 | tun_ali_11_p004 | arabizi | — | « 9bal el jom3a » CONTRAINTE |  | ne pas annoter |
| D230 | tun_ali_12_p004 | arabe | — | « قبل الجمعة » CONTRAINTE |  | ne pas annoter |

## Prix en INDICATEUR au lieu de DONNEE_SENSIBLE (12)

Règle du guide :

- Guide v2, section 4, **cas 5** (Montant : sensible ou pas ?) : « un prix, un coût, un chiffre d'affaires ou une marge est DONNEE_SENSIBLE. Un plafond de budget dans une contrainte reste dans la CONTRAINTE. »
- Guide v2, section 2, ligne DONNEE_SENSIBLE, colonne « Définition » : « Identifiant ou chiffre confidentiel : CA, prix de vente, coût, marge, salaire … » ; exemple « TND 210,000 ».
- Guide v2, section 6, ligne « Montants et quantités » : « Prix et coûts sensibles ».
- Les deux montants de remboursement (D085, D105) sont rangés ici ; en D105, l'autre étiquette est CONTRAINTE, pas INDICATEUR.

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D038 | tun_ali_03_p000 | arabizi | « 2.450 DT/kg » DONNEE_SENSIBLE | « 2.450 DT/kg » INDICATEUR |  | version Ali |
| D042 | tun_ali_03_p001 | arabizi | « 2.380 DT/kg » DONNEE_SENSIBLE | « 2.380 DT/kg » INDICATEUR |  | version Ali |
| D043 | tun_ali_03_p001 | arabizi | « 2.250 » DONNEE_SENSIBLE | « 2.250 » INDICATEUR |  | version Ali |
| D046 | tun_ali_03_p002 | arabizi | « 2.500 DT/kg » DONNEE_SENSIBLE | « 2.500 DT/kg » INDICATEUR |  | version Ali |
| D056 | tun_ali_03_p004 | arabizi | « 2.300 DT/kg » DONNEE_SENSIBLE | « 2.300 DT/kg » INDICATEUR |  | version Ali |
| D059 | tun_ali_04_p000 | arabe | « 2.450 دينار/كغ » DONNEE_SENSIBLE | « 2.450 دينار/كغ » INDICATEUR |  | version Ali |
| D063 | tun_ali_04_p001 | arabe | « 2.380 دينار/كغ » DONNEE_SENSIBLE | « 2.380 دينار/كغ » INDICATEUR |  | version Ali |
| D064 | tun_ali_04_p001 | arabe | « 2.250 » DONNEE_SENSIBLE | « 2.250 » INDICATEUR |  | version Ali |
| D067 | tun_ali_04_p002 | arabe | « 2.500 دينار/كغ » DONNEE_SENSIBLE | « 2.500 دينار/كغ » INDICATEUR |  | version Ali |
| D076 | tun_ali_04_p004 | arabe | « 2.300 دينار/كغ » DONNEE_SENSIBLE | « 2.300 دينار/كغ » INDICATEUR |  | version Ali |
| D085 | tun_ali_05_p001 | arabizi | « 4.500 DT » DONNEE_SENSIBLE | « 4.500 DT » INDICATEUR |  | version Ali |
| D105 | tun_ali_06_p001 | arabe | « 4.500 دينار » DONNEE_SENSIBLE | « تعويض 4.500 دينار » CONTRAINTE | B : CONTRAINTE (et non INDICATEUR), « تعويض » inclus | version Ali |

## Mot « lot / contrat » inclus ou non (et « matricule ») (19)

Règle du guide :

- Guide v2, section 2, ligne DONNEE_SENSIBLE, colonne « Définition » : « … n° de contrat, de lot, de rapport, e-mail, téléphone, matricule » ; exemples : « contrat n° 2024-189 », « 26B114 », « NCR-0932 ».
- Guide v2, section 1 : « Une entité = un seul span. »
- Aucun cas limite numéroté ne dit si le mot « lot », « contrat » (« كونترا ») ou « matricule » (« الماتريكول ») entre dans le span ; seul l'exemple « contrat n° 2024-189 » le contient. D175 (« الماتريكول ») est rangé ici.

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D003 | tun_ali_01_p001 | arabizi | « L-2024-118 » DONNEE_SENSIBLE | « lot L-2024-118 » DONNEE_SENSIBLE |  | version Boutheina |
| D021 | tun_ali_02_p001 | arabe | « L-2024-118 » DONNEE_SENSIBLE | « اللوط L-2024-118 » DONNEE_SENSIBLE |  | version Boutheina |
| D080 | tun_ali_05_p000 | arabizi | « L-2024-207 » DONNEE_SENSIBLE | « lot L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D083 | tun_ali_05_p001 | arabizi | « L-2024-207 » DONNEE_SENSIBLE | « lot L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D089 | tun_ali_05_p003 | arabizi | « L-2024-207 » DONNEE_SENSIBLE | « lot L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D093 | tun_ali_05_p004 | arabizi | « C-2024-88 » DONNEE_SENSIBLE | « contrat C-2024-88 » DONNEE_SENSIBLE |  | version Boutheina |
| D100 | tun_ali_06_p000 | arabe | « L-2024-207 » DONNEE_SENSIBLE | « اللوط L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D104 | tun_ali_06_p001 | arabe | « L-2024-207 » DONNEE_SENSIBLE | « اللوط L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D110 | tun_ali_06_p003 | arabe | « L-2024-207 » DONNEE_SENSIBLE | « اللوط L-2024-207 » DONNEE_SENSIBLE |  | version Boutheina |
| D115 | tun_ali_06_p004 | arabe | « C-2024-88 » DONNEE_SENSIBLE | « كونترا C-2024-88 » DONNEE_SENSIBLE |  | version Boutheina |
| D122 | tun_ali_07_p001 | arabizi | « T-2024-55 » DONNEE_SENSIBLE | « lot T-2024-55 » DONNEE_SENSIBLE |  | version Boutheina |
| D175 | tun_ali_10_p001 | arabe | « 4471 » DONNEE_SENSIBLE | « الماتريكول 4471 » DONNEE_SENSIBLE | « الماتريكول » (matricule) inclus ou non | version Boutheina |
| D185 | tun_ali_10_p004 | arabe | « C-2024-31 » DONNEE_SENSIBLE | « الكونترا C-2024-31 » DONNEE_SENSIBLE |  | version Boutheina |
| D195 | tun_ali_11_p000 | arabizi | « G-2024-19 » DONNEE_SENSIBLE | « lot G-2024-19 » DONNEE_SENSIBLE |  | version Boutheina |
| D204 | tun_ali_11_p003 | arabizi | « G-2024-19 » DONNEE_SENSIBLE | « lot G-2024-19 » DONNEE_SENSIBLE |  | version Boutheina |
| D209 | tun_ali_11_p004 | arabizi | « G-2024-19 » DONNEE_SENSIBLE | « lot G-2024-19 » DONNEE_SENSIBLE |  | version Boutheina |
| D214 | tun_ali_12_p000 | arabe | « G-2024-19 » DONNEE_SENSIBLE | « لوط G-2024-19 » DONNEE_SENSIBLE |  | version Boutheina |
| D224 | tun_ali_12_p003 | arabe | « G-2024-19 » DONNEE_SENSIBLE | « اللوط G-2024-19 » DONNEE_SENSIBLE |  | version Boutheina |
| D229 | tun_ali_12_p004 | arabe | « G-2024-19 » DONNEE_SENSIBLE | « على اللوط G-2024-19 » DONNEE_SENSIBLE | B inclut « على » et « اللوط » | « اللوط G-2024-19 » DONNEE_SENSIBLE |

## Quantité en PRODUIT (4)

Règle du guide :

- Guide v2, section 4, **cas 5** : « Une quantité produite ou une durée est un INDICATEUR. »
- Guide v2, section 2, ligne DONNEE_SENSIBLE, colonne « Ne pas annoter » : « Quantités produites … » ; ligne PRODUIT, colonne « Définition » : « Produit, référence ou gamme fabriqués ou vendus, avec ses qualificatifs ».
- Guide v2, section 6, ligne « Montants et quantités » : « quantités = INDICATEUR ».

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D041 | tun_ali_03_p001 | arabizi | « 450 tonnes » PRODUIT | « lot 450 tonnes » PRODUIT | les deux en PRODUIT ; B inclut « lot » | « 450 tonnes » INDICATEUR |
| D050 | tun_ali_03_p003 | arabizi | « 450 tonnes » PRODUIT | « 450 tonnes » INDICATEUR |  | « 450 tonnes » INDICATEUR |
| D062 | tun_ali_04_p001 | arabe | « 450 طن » PRODUIT | « اللوط 450 طن » PRODUIT | les deux en PRODUIT ; B inclut « اللوط » | « 450 طن » INDICATEUR |
| D070 | tun_ali_04_p003 | arabe | « 450 طن » PRODUIT | « 450 طن » INDICATEUR |  | « 450 طن » INDICATEUR |

## Valeur séparée de son indicateur (33)

Règle du guide :

- Guide v2, section 4, **cas 7** (Indicateur et valeur) : « un seul span de l'indicateur jusqu'à sa valeur quand ils se suivent (« MTBF of 10 hours », « average lead time of 2 days »). »
- Guide v2, section 2, ligne INDICATEUR, colonne « Ne pas annoter » : « La valeur seule détachée de son indicateur (on l'inclut dans le span de l'indicateur) ».
- Quand une partie est en PROCESSUS : section 4, **cas 6** (« Une grandeur qu'on mesure (« taux de rebut », « MTBF de 10 heures ») est un INDICATEUR »).
- Quand un identifiant de lot est dans l'indicateur (D196, D215) : section 1 (« Pas de chevauchement, pas d'imbrication … on prend la plus sensible ») et ordre de priorité de la section 2.

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D008 | tun_ali_01_p002 | arabizi | « production te7t 60% » INDICATEUR | « 60% » INDICATEUR |  | version Ali |
| D018 | tun_ali_01_p004 | arabizi | « rebut zed 12% » INDICATEUR | « rebut » PROCESSUS ; « 12% » INDICATEUR | B : « rebut » en PROCESSUS et la valeur à part | version Ali |
| D026 | tun_ali_02_p002 | arabe | « الإنتاج تحت 60% » INDICATEUR | « الإنتاج » PROCESSUS ; « 60% » INDICATEUR | B : « الإنتاج » en PROCESSUS et la valeur à part | version Ali |
| D036 | tun_ali_02_p004 | arabe | « ريبو زاد 12% » INDICATEUR | « والريبو » PROCESSUS ; « 12% » INDICATEUR | A laisse « وال » hors du span ; B inclut « و » et « ال », « والريبو » en PROCESSUS et la valeur à part | version Ali |
| D045 | tun_ali_03_p002 | arabizi | — | « el delai » CONTRAINTE | B annote « el delai » à part ; « 15 joum » (INDICATEUR) est identique chez les deux | « delai 15 joum » INDICATEUR |
| D066 | tun_ali_04_p002 | arabe | « 15 يوم » INDICATEUR | « الديلي 15 يوم » CONTRAINTE | A : valeur seule en INDICATEUR ; B : « الديلي 15 يوم » en CONTRAINTE | « الديلي 15 يوم » INDICATEUR |
| D090 | tun_ali_05_p003 | arabizi | « 40 carton » INDICATEUR | « n9ess 40 carton » INDICATEUR |  | version Ali |
| D094 | tun_ali_05_p004 | arabizi | « 5 joum » INDICATEUR | « retard 5 joum » INDICATEUR |  | version Ali |
| D101 | tun_ali_06_p000 | arabe | « 5 أيام » INDICATEUR | « تعطّل 5 أيام » INDICATEUR |  | version Ali |
| D107 | tun_ali_06_p002 | arabe | « 3 أيام » INDICATEUR | « تعطّل على الحدود 3 أيام » INDICATEUR |  | version Ali |
| D111 | tun_ali_06_p003 | arabe | « 40 كرتونة » INDICATEUR | « ناقص 40 كرتونة » INDICATEUR |  | version Ali |
| D116 | tun_ali_06_p004 | arabe | « 5 أيام » INDICATEUR | « التأخير 5 أيام » INDICATEUR |  | version Ali |
| D126 | tun_ali_07_p003 | arabizi | « rebut wasel 7.2% » INDICATEUR | « 7.2% » INDICATEUR |  | version Ali |
| D128 | tun_ali_07_p004 | arabizi | « s5ana 95 degrés » INDICATEUR | « 95 degrés » INDICATEUR |  | version Ali |
| D132 | tun_ali_08_p000 | arabe | « نسبة الريبو وصلت 7.2% » INDICATEUR | « 7.2% » INDICATEUR |  | version Ali |
| D139 | tun_ali_08_p002 | arabe | « نسبة الريبو 7.2% » INDICATEUR | « 7.2% » INDICATEUR |  | version Ali |
| D142 | tun_ali_08_p003 | arabe | « الريبو وصل 7.2% » INDICATEUR | « 7.2% » INDICATEUR |  | version Ali |
| D143 | tun_ali_08_p003 | arabe | « الإنتاج عندو 8500 قطعة/يوم » INDICATEUR | « 8500 قطعة/يوم » INDICATEUR |  | version Ali |
| D146 | tun_ali_08_p004 | arabe | « حرارة 95 درجة » INDICATEUR | « 95 درجة » INDICATEUR |  | version Ali |
| D147 | tun_ali_08_p004 | arabe | « ريبو زاد 2% » INDICATEUR | « 2% » INDICATEUR |  | version Ali |
| D151 | tun_ali_09_p000 | arabizi | « taux d'absentéisme wasel 11% » INDICATEUR | « 11% » INDICATEUR |  | version Ali |
| D152 | tun_ali_09_p000 | arabizi | « heures sup zedou 320 sa3a » INDICATEUR | « 320 sa3a » INDICATEUR |  | version Ali |
| D158 | tun_ali_09_p002 | arabizi | « heures sup 320 sa3a » INDICATEUR | « 320 sa3a » INDICATEUR |  | version Ali |
| D163 | tun_ali_09_p003 | arabizi | « taux 11% » INDICATEUR | « 11% » INDICATEUR |  | version Ali |
| D170 | tun_ali_10_p000 | arabe | « نسبة الغياب وصلت 11% » INDICATEUR | « 11% » INDICATEUR |  | version Ali |
| D171 | tun_ali_10_p000 | arabe | « ساعات الإضافية زادو 320 ساعة » INDICATEUR | « 320 ساعة » INDICATEUR |  | version Ali |
| D179 | tun_ali_10_p002 | arabe | « ساعات الإضافية 320 ساعة » INDICATEUR | « 320 ساعة » INDICATEUR |  | version Ali |
| D183 | tun_ali_10_p003 | arabe | « 5 منهم غايبين 3 أيام » INDICATEUR | « 5 منهم » INDICATEUR ; « 3 أيام » INDICATEUR | B coupe en deux spans | version Ali |
| D196 | tun_ali_11_p001 | arabizi | « viscosité lot G-2024-19 waslet 1200 cP » INDICATEUR | « mesure mte3 la viscosité » PROCESSUS ; « lot G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR | A : un INDICATEUR qui contient l'identifiant de lot ; B : PROCESSUS + DONNEE_SENSIBLE + INDICATEUR | « viscosité » INDICATEUR ; « lot G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR |
| D201 | tun_ali_11_p002 | arabizi | « densité 1.18 g/cm3 » INDICATEUR | « el mesure mte3 el densité » PROCESSUS ; « 1.18 g/cm3 » INDICATEUR | B : « el mesure mte3 el densité » en PROCESSUS et la valeur à part | version Ali |
| D206 | tun_ali_11_p004 | arabizi | « pH 8.4 » INDICATEUR | « mesure mte3 el pH » PROCESSUS ; « 8.4 » INDICATEUR | B : « mesure mte3 el pH » en PROCESSUS et la valeur à part | version Ali |
| D215 | tun_ali_12_p001 | arabe | « اللزوجة لوط G-2024-19 وصل 1200 cP » INDICATEUR | « القيس متاع اللزوجة » PROCESSUS ; « لوط G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR | A : un INDICATEUR qui contient l'identifiant de lot ; B : PROCESSUS + DONNEE_SENSIBLE + INDICATEUR | « اللزوجة » INDICATEUR ; « لوط G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR |
| D221 | tun_ali_12_p002 | arabe | « الكثافة 1.18 g/cm3 » INDICATEUR | « القيس متاع الكثافة » PROCESSUS ; « 1.18 g/cm3 » INDICATEUR | B : « القيس متاع الكثافة » en PROCESSUS et la valeur à part | version Ali |

## Contrainte coupée (14)

Règle du guide :

- Guide v2, section 4, **cas 3** (Valeur dans une contrainte) : « on annote toute la proposition, du sujet ou du verbe jusqu'à la valeur incluse, en un seul span. « le budget alloué ne doit pas dépasser 8000 DT » = une CONTRAINTE. On n'annote ni « 8000 DT » seul, ni « 4 hours per week » à part. »
- Guide v2, section 4, **cas 4** : « une CONTRAINTE par condition … L'introduction n'est jamais incluse. »
- Guide v2, section 4, **cas 5** : « Un plafond de budget dans une contrainte reste dans la CONTRAINTE. »
- Rangés ici : les désaccords où l'un des deux annote une CONTRAINTE et où les deux ne s'accordent pas sur sa portée (« objectif », « spécification », « remise » inclus ou non ; valeur seule ; valeur coupée du reste).

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D053 | tun_ali_03_p003 | arabizi | « contrainte budget 120k DT » CONTRAINTE | « contrainte budget » CONTRAINTE ; « 120k DT » INDICATEUR | B coupe la valeur « 120k DT » en INDICATEUR | version Ali |
| D073 | tun_ali_04_p003 | arabe | « قيد ميزانية 120 ألف دينار » CONTRAINTE | « قيد ميزانية » CONTRAINTE ; « 120 ألف دينار » INDICATEUR | B coupe la valeur « 120 ألف دينار » en INDICATEUR | version Ali |
| D096 | tun_ali_05_p004 | arabizi | « 5% » INDICATEUR | « remise 5% » CONTRAINTE | A : « 5% » en INDICATEUR ; B : « remise 5% » en CONTRAINTE | version Boutheina |
| D118 | tun_ali_06_p004 | arabe | « 5% » INDICATEUR | « تخفيض 5% » CONTRAINTE | A : « 5% » en INDICATEUR ; B : « تخفيض 5% » en CONTRAINTE | version Boutheina |
| D124 | tun_ali_07_p002 | arabizi | « 5% » CONTRAINTE | « objectif 5% » CONTRAINTE | B inclut « objectif » | version Boutheina |
| D140 | tun_ali_08_p002 | arabe | « 5% » CONTRAINTE | « الهدف 5% » CONTRAINTE | B inclut « الهدف » | version Boutheina |
| D159 | tun_ali_09_p002 | arabizi | « budget 12.000 DT » CONTRAINTE | « 12.000 DT » INDICATEUR | A : « budget 12.000 DT » en CONTRAINTE ; B : la valeur seule en INDICATEUR | version Ali |
| D160 | tun_ali_09_p002 | arabizi | « 15% » INDICATEUR | « 15% » CONTRAINTE | même span « 15% » : INDICATEUR (A) contre CONTRAINTE (B), dans « lazem n9assou 15% » | « lazem n9assou 15% » CONTRAINTE |
| D164 | tun_ali_09_p003 | arabizi | « 6% » CONTRAINTE | « objectif 6% » CONTRAINTE | B inclut « objectif » | version Boutheina |
| D180 | tun_ali_10_p002 | arabe | « 12.000 دينار » CONTRAINTE | « 12.000 دينار » INDICATEUR | même span : CONTRAINTE (A) contre INDICATEUR (B) ; « الميزانية » hors du span chez les deux | version Ali |
| D181 | tun_ali_10_p002 | arabe | « 15% » INDICATEUR | « 15% » CONTRAINTE | même span « 15% » : INDICATEUR (A) contre CONTRAINTE (B), dans « لازم ننقصو 15% » | « لازم ننقصو 15% » CONTRAINTE |
| D184 | tun_ali_10_p003 | arabe | « 6% » CONTRAINTE | « الهدف 6% » CONTRAINTE | B inclut « الهدف » | version Boutheina |
| D197 | tun_ali_11_p001 | arabizi | « 900-1000 cP » CONTRAINTE | « spécification 900-1000 cP » CONTRAINTE | B inclut « spécification » | version Boutheina |
| D216 | tun_ali_12_p001 | arabe | « 900-1000 cP » CONTRAINTE | « المواصفة 900-1000 cP » CONTRAINTE | B inclut « المواصفة » | version Boutheina |

## ORG / SITE confondus (1)

Règle du guide :

- Guide v2, section 2, lignes ORG (« Nom d'entreprise, client, fournisseur, organisme … ») et SITE (« Lieu précis rattachable à l'entreprise : usine, ville, zone industrielle, adresse »).
- Guide v2, section 1 : « Si deux étiquettes sont possibles, on prend la plus sensible » ; ordre de priorité de la section 2 : « … PERSONNE > ORG > SITE … ».

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D002 | tun_ali_01_p001 | arabizi | « Sté Plastique Sfax » ORG | « Sté Plastique Sfax » SITE |  | version Ali |

## Entité présente chez un seul annotateur (72)

Règle du guide :

- Guide v2, section 2 : définition et colonne « Ne pas annoter » de l'étiquette concernée, notamment :
  - PRODUIT : ne pas annoter « Catégorie générique seule : « des câbles » » ;
  - PROCESSUS : « Procédé, méthode, étape de fabrication, méthode d'analyse ou de gestion » ; ne pas annoter « Le mot « projet », « étude », « diagnostic » seul » ;
  - CONTRAINTE : « Exigence, limite, obligation, condition à respecter » ; ne pas annoter « L'introduction » ;
  - INDICATEUR : « Grandeur mesurée, avec sa valeur quand elle est collée à elle ».
- Guide v2, section 4, **cas 6** (INDICATEUR ou PROCESSUS ?) selon le cas.
- Guide v2, section 5, point 4 : un doute non couvert va dans `docs/questions_annotation.md`.
- Ne sont rangées ici que les entités sans chevauchement avec l'autre annotateur et qui n'entrent dans aucune catégorie précédente (fonction seule, mot générique ou date annotés par un seul annotateur sont dans leur catégorie).

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D005 | tun_ali_01_p001 | arabizi | — | « vibration kbira » INDICATEUR |  | version Boutheina |
| D006 | tun_ali_01_p001 | arabizi | — | « el commande » PRODUIT | PRODUIT générique (« commande ») | ne pas annoter |
| D009 | tun_ali_01_p002 | arabizi | — | « delai » CONTRAINTE |  | ne pas annoter |
| D010 | tun_ali_01_p002 | arabizi | — | « fil khatar » CONTRAINTE |  | ne pas annoter |
| D012 | tun_ali_01_p003 | arabizi | « moteur » EQUIPEMENT | — | B annote « machine » (D013), sans chevauchement | version Ali |
| D013 | tun_ali_01_p003 | arabizi | — | « machine » EQUIPEMENT | A annote « moteur » (D012), sans chevauchement | version Boutheina |
| D014 | tun_ali_01_p004 | arabizi | — | « qualité » INDICATEUR |  | version Boutheina |
| D019 | tun_ali_02_p000 | arabe | — | « طاحت من الصباح » PROCESSUS |  | ne pas annoter |
| D020 | tun_ali_02_p000 | arabe | — | « الكوموند » PRODUIT | PRODUIT générique (« الكوموند ») | ne pas annoter |
| D023 | tun_ali_02_p001 | arabe | — | « اهتزاز كبير » INDICATEUR |  | version Boutheina |
| D024 | tun_ali_02_p001 | arabe | — | « الكوموند » PRODUIT | PRODUIT générique (« الكوموند ») | ne pas annoter |
| D027 | tun_ali_02_p002 | arabe | — | « والديلي » CONTRAINTE | « و » collé inclus | ne pas annoter |
| D029 | tun_ali_02_p002 | arabe | — | « في الخطر » CONTRAINTE |  | ne pas annoter |
| D032 | tun_ali_02_p003 | arabe | — | « الماكينة » EQUIPEMENT |  | version Boutheina |
| D033 | tun_ali_02_p004 | arabe | — | « الجودة » PROCESSUS |  | « الجودة » INDICATEUR |
| D039 | tun_ali_03_p000 | arabizi | — | « commande » PRODUIT | PRODUIT générique (« commande ») | ne pas annoter |
| D040 | tun_ali_03_p001 | arabizi | — | « negocier » PROCESSUS |  | ne pas annoter |
| D047 | tun_ali_03_p002 | arabizi | — | « commande » PRODUIT | PRODUIT générique (« commande ») | ne pas annoter |
| D049 | tun_ali_03_p003 | arabizi | — | « conteneur mte3 el fer » EQUIPEMENT |  | version Boutheina |
| D052 | tun_ali_03_p003 | arabizi | — | « prix 9dim » INDICATEUR |  | version Boutheina |
| D054 | tun_ali_03_p004 | arabizi | — | « achats » PROCESSUS |  | ne pas annoter |
| D055 | tun_ali_03_p004 | arabizi | — | « prix » INDICATEUR |  | version Boutheina |
| D060 | tun_ali_04_p000 | arabe | — | « الكوموند الجاية » PRODUIT | PRODUIT générique (« الكوموند الجاية ») | ne pas annoter |
| D061 | tun_ali_04_p001 | arabe | — | « نتفاوض » PROCESSUS |  | ne pas annoter |
| D068 | tun_ali_04_p002 | arabe | — | « الكوموند » PRODUIT | PRODUIT générique (« الكوموند ») | ne pas annoter |
| D069 | tun_ali_04_p003 | arabe | — | « الكونتينر متاع الحديد » EQUIPEMENT |  | version Boutheina |
| D072 | tun_ali_04_p003 | arabe | — | « البري القديم » INDICATEUR |  | version Boutheina |
| D074 | tun_ali_04_p004 | arabe | — | « المشتريات » PROCESSUS |  | ne pas annoter |
| D075 | tun_ali_04_p004 | arabe | — | « البري » INDICATEUR |  | version Boutheina |
| D077 | tun_ali_04_p004 | arabe | — | « إلا نتحوّلو » PROCESSUS |  | ne pas annoter |
| D079 | tun_ali_05_p000 | arabizi | — | « livraison » PROCESSUS |  | ne pas annoter |
| D081 | tun_ali_05_p000 | arabizi | — | « produit » PRODUIT | PRODUIT générique (« produit ») | ne pas annoter |
| D084 | tun_ali_05_p001 | arabizi | — | « remboursement » PROCESSUS |  | ne pas annoter |
| D091 | tun_ali_05_p003 | arabizi | — | « qualité mte3 el produit mahich behia » INDICATEUR |  | version Boutheina |
| D095 | tun_ali_05_p004 | arabizi | — | « 3al delai » CONTRAINTE |  | ne pas annoter |
| D097 | tun_ali_05_p004 | arabizi | — | « nkhesrou el client » CONTRAINTE |  | ne pas annoter |
| D098 | tun_ali_06_p000 | arabe | « شركة سوق تونس » ORG | — | ORG annotée par A seulement ; passage jumeau tun_ali_05_p000 : annotée par les deux | version Ali |
| D099 | tun_ali_06_p000 | arabe | — | « الديليفري » PROCESSUS |  | ne pas annoter |
| D102 | tun_ali_06_p000 | arabe | — | « والمنتوج » PRODUIT | PRODUIT générique ; « و » collé inclus | ne pas annoter |
| D108 | tun_ali_06_p002 | arabe | — | « ينقص الكوموند » PROCESSUS |  | ne pas annoter |
| D112 | tun_ali_06_p003 | arabe | — | « الجودة متاع المنتوج ماهيش باهية » INDICATEUR |  | version Boutheina |
| D113 | tun_ali_06_p003 | arabe | — | « عيّط » PROCESSUS |  | ne pas annoter |
| D117 | tun_ali_06_p004 | arabe | — | « الديلي » CONTRAINTE |  | ne pas annoter |
| D119 | tun_ali_06_p004 | arabe | — | « نخسرو الحريف » CONTRAINTE |  | ne pas annoter |
| D120 | tun_ali_07_p000 | arabizi | — | « réunion qualité » PROCESSUS |  | ne pas annoter |
| D125 | tun_ali_07_p003 | arabizi | — | « réunion mte3 qualité » PROCESSUS |  | ne pas annoter |
| D129 | tun_ali_07_p004 | arabizi | — | « maintenance » PROCESSUS |  | ne pas annoter |
| D130 | tun_ali_07_p004 | arabizi | — | « audit ISO » CONTRAINTE |  | ne pas annoter |
| D131 | tun_ali_08_p000 | arabe | — | « اجتماع الجودة » PROCESSUS |  | ne pas annoter |
| D141 | tun_ali_08_p003 | arabe | — | « الجودة » PROCESSUS |  | ne pas annoter |
| D148 | tun_ali_08_p004 | arabe | — | « صيانة » PROCESSUS |  | ne pas annoter |
| D149 | tun_ali_08_p004 | arabe | — | « الأوديت ISO » CONTRAINTE |  | ne pas annoter |
| D156 | tun_ali_09_p001 | arabizi | — | « entretien » PROCESSUS |  | ne pas annoter |
| D167 | tun_ali_09_p004 | arabizi | — | « heures sup » PROCESSUS |  | ne pas annoter |
| D168 | tun_ali_09_p004 | arabizi | — | « el budget mahouch kif kif » CONTRAINTE |  | ne pas annoter |
| D176 | tun_ali_10_p001 | arabe | — | « مقابلة » PROCESSUS |  | ne pas annoter |
| D188 | tun_ali_10_p004 | arabe | — | « ساعات إضافية » PROCESSUS |  | ne pas annoter |
| D189 | tun_ali_10_p004 | arabe | — | « الميزانية » CONTRAINTE |  | ne pas annoter |
| D190 | tun_ali_10_p004 | arabe | — | « قرار » PROCESSUS |  | ne pas annoter |
| D193 | tun_ali_11_p000 | arabizi | — | « pH » INDICATEUR |  | version Boutheina |
| D194 | tun_ali_11_p000 | arabizi | — | « produit » PRODUIT | PRODUIT générique (« produit ») | ne pas annoter |
| D198 | tun_ali_11_p001 | arabizi | — | « contrôle » PROCESSUS |  | ne pas annoter |
| D202 | tun_ali_11_p003 | arabizi | — | « rapport » PROCESSUS |  | ne pas annoter |
| D207 | tun_ali_11_p004 | arabizi | — | « spécification » CONTRAINTE |  | ne pas annoter |
| D208 | tun_ali_11_p004 | arabizi | — | « analyse » PROCESSUS |  | ne pas annoter |
| D212 | tun_ali_12_p000 | arabe | — | « pH » INDICATEUR |  | version Boutheina |
| D213 | tun_ali_12_p000 | arabe | — | « المنتوج » PRODUIT | PRODUIT générique (« المنتوج ») | ne pas annoter |
| D217 | tun_ali_12_p001 | arabe | — | « مراقبة » PROCESSUS |  | ne pas annoter |
| D220 | tun_ali_12_p002 | arabe | « خطأ 0.3 » INDICATEUR | — | jumeau arabizi tun_ali_11_p002 : « erreur 0.3 » annotée par les deux | version Ali |
| D222 | tun_ali_12_p003 | arabe | — | « التقرير » PROCESSUS |  | ne pas annoter |
| D227 | tun_ali_12_p004 | arabe | — | « المواصفة » CONTRAINTE |  | ne pas annoter |
| D228 | tun_ali_12_p004 | arabe | — | « التحليل » PROCESSUS |  | ne pas annoter |

## Autre (19)

**À trancher par Ali et Boutheina.**

| n° | passage | écriture | Ali (A) | Boutheina (B) | note | décision |
|---|---|---|---|---|---|---|
| D004 | tun_ali_01_p001 | arabizi | « KM-450 » EQUIPEMENT | « machine reference KM-450 » EQUIPEMENT | B inclut « machine reference » | version Boutheina |
| D015 | tun_ali_01_p004 | arabizi | « el wa9te 7atet fi el production » INDICATEUR | « production » INDICATEUR | A : toute la proposition ; B : « production » seul | version Ali |
| D017 | tun_ali_01_p004 | arabizi | « 4 sa3at » INDICATEUR | « 4 sa3at » CONTRAINTE | même span, étiquettes différentes | version Ali |
| D022 | tun_ali_02_p001 | arabe | « KM-450 » EQUIPEMENT | « الماكينة المرجع KM-450 » EQUIPEMENT | B inclut « الماكينة المرجع » | version Boutheina |
| D034 | tun_ali_02_p004 | arabe | « الوقت حطّت في الإنتاج » INDICATEUR | « الإنتاج » PROCESSUS | A : toute la proposition ; B : « الإنتاج » seul, en PROCESSUS | version Ali |
| D086 | tun_ali_05_p002 | arabizi | « camion » EQUIPEMENT | « camion mte3 el livraison » EQUIPEMENT | B inclut « mte3 el livraison » | « camion mte3 el livraison » EQUIPEMENT |
| D106 | tun_ali_06_p002 | arabe | « كاميون » EQUIPEMENT | « الكاميون متاع الديليفري » EQUIPEMENT | A laisse « ال » hors du span ; B inclut l'article et « متاع الديليفري » | « كاميون متاع الديليفري » EQUIPEMENT |
| D114 | tun_ali_06_p003 | arabe | « 98 765 432 » DONNEE_SENSIBLE | « 98 765 432 » PROCESSUS | même span, DONNEE_SENSIBLE contre PROCESSUS | version Ali |
| D134 | tun_ali_08_p000 | arabe | « ISO 9001 » PROCESSUS | « الأوديت ISO 9001 » PROCESSUS | A laisse « الأوديت » hors du span ; jumeau arabizi tun_ali_07_p000 : « audit ISO 9001 » chez les deux | version Boutheina |
| D135 | tun_ali_08_p001 | arabe | « سي كريم » PERSONNE | « كريم » PERSONNE | titre « سي » inclus (A) ou non (B) | version Ali |
| D136 | tun_ali_08_p001 | arabe | « الماكينة متاع النسيج » EQUIPEMENT | « النسيج » EQUIPEMENT | B n'annote que « النسيج » | version Ali |
| D138 | tun_ali_08_p002 | arabe | « لالّة إيناس » PERSONNE | « إيناس » PERSONNE | titre « لالّة » inclus (A) ou non (B) | version Ali |
| D145 | tun_ali_08_p004 | arabe | « سي كريم » PERSONNE | « كريم » PERSONNE | titre « سي » inclus (A) ou non (B) | version Ali |
| D154 | tun_ali_09_p001 | arabizi | « Si Fethi » PERSONNE | « Fethi » PERSONNE | titre « Si » inclus (A) ou non (B) | version Ali |
| D162 | tun_ali_09_p003 | arabizi | « 45 3amel » INDICATEUR | « 3andou 45 3amel » INDICATEUR | B inclut « 3andou » | version Boutheina |
| D165 | tun_ali_09_p004 | arabizi | « Si Fethi » PERSONNE | « Fethi » PERSONNE | titre « Si » inclus (A) ou non (B) | version Ali |
| D173 | tun_ali_10_p001 | arabe | « سي فتحي » PERSONNE | « فتحي » PERSONNE | titre « سي » inclus (A) ou non (B) | version Ali |
| D178 | tun_ali_10_p002 | arabe | « لالّة أمل » PERSONNE | « أمل » PERSONNE | titre « لالّة » inclus (A) ou non (B) | version Ali |
| D225 | tun_ali_12_p003 | arabe | « المفاعل R-2 » EQUIPEMENT | « R-2 » EQUIPEMENT | B laisse « المفاعل » hors du span ; jumeau arabizi : « réacteur R-2 » chez les deux | version Ali |
