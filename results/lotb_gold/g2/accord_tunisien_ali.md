# Accord inter-annotateurs, jeu tunisien : ali

Annotateurs : ali (A) et boutheina (B), à l'aveugle, sans pré-annotation. Kappa de Cohen au niveau des mots (`cfdata.agreement`, tokenisation cfdata), étiquette du mot ou `O`. Cible : kappa ≥ 0,700.

**Kappa global : 0,636** (60 passages, 1662 mots ; accord brut 0,748) : cible NON atteinte.

## Par écriture

| écriture | passages | mots | kappa | accord brut |
|---|---|---|---|---|
| arabe | 30 | 710 | 0,607 | 0,708 |
| arabizi | 30 | 952 | 0,658 | 0,777 |

## Par étiquette (l'étiquette contre tout le reste)

| étiquette | mots A | mots B | kappa |
|---|---|---|---|
| ORG | 82 | 98 | 0,824 |
| PERSONNE | 76 | 84 | 0,856 |
| SITE | 37 | 49 | 0,857 |
| DONNEE_SENSIBLE | 164 | 147 | 0,769 |
| PRODUIT | 10 | 21 | 0,382 |
| EQUIPEMENT | 38 | 53 | 0,740 |
| PROCESSUS | 19 | 85 | 0,353 |
| INDICATEUR | 225 | 238 | 0,606 |
| CONTRAINTE | 39 | 121 | 0,326 |

n/a : étiquette employée par aucun des deux annotateurs.

## Désaccords à arbitrer (60 passages)

### tun_ali_01_p000 (arabizi, 1 mots en désaccord)

> el machine ta3 el injection ta7et mel sbe7, 3andha 3otla sghira w ma tnajemch tkemel el commande. 3ayetli Si Mourad 3al 71 234 567 w 9alli jay.

- seulement A : « machine ta3 el injection » EQUIPEMENT
- seulement B : « el machine ta3 el injection » EQUIPEMENT
- mots : el (O / EQUIPEMENT)
- décision : 

### tun_ali_01_p001 (arabizi, 14 mots en désaccord)

> Sté Plastique Sfax, lot L-2024-118, el machine reference KM-450 3andha vibration kbira, lazem n7ottou el commande 9bal el jom3a.

- seulement A : « Sté Plastique Sfax » ORG ; « L-2024-118 » DONNEE_SENSIBLE ; « KM-450 » EQUIPEMENT
- seulement B : « Sté Plastique Sfax » SITE ; « lot L-2024-118 » DONNEE_SENSIBLE ; « machine reference KM-450 » EQUIPEMENT ; « vibration kbira » INDICATEUR ; « el commande » PRODUIT ; « 9bal el jom3a » CONTRAINTE
- mots : Sté (ORG / SITE) ; Plastique (ORG / SITE) ; Sfax (ORG / SITE) ; lot (O / DONNEE_SENSIBLE) ; machine (O / EQUIPEMENT) ; reference (O / EQUIPEMENT) ; vibration (O / INDICATEUR) ; kbira (O / INDICATEUR) ; el (O / PRODUIT) ; commande (O / PRODUIT) ; 9 (O / CONTRAINTE) ; bal (O / CONTRAINTE) ; el (O / CONTRAINTE) ; jom3a (O / CONTRAINTE)
- décision : 

### tun_ali_01_p002 (arabizi, 5 mots en désaccord)

> mail mte3 el chef: mourad.benali@plastique-sfax.tn, 9alli el production te7t 60% w el delai mte3 el client Sté Delta fi Tunis 9rib ykoun fil khatar.

- seulement A : « production te7t 60% » INDICATEUR
- seulement B : « 60% » INDICATEUR ; « delai » CONTRAINTE ; « fil khatar » CONTRAINTE
- mots : production (INDICATEUR / O) ; te7t (INDICATEUR / O) ; delai (O / CONTRAINTE) ; fil (O / CONTRAINTE) ; khatar (O / CONTRAINTE)
- décision : 

### tun_ali_01_p003 (arabizi, 3 mots en désaccord)

> fi el atelier ZI Poudriere 2, el technicien Ali Trabelsi 9al el moteur mte3 el machine 3andou s5ana 3alia, 7ajet zayda 3al 85 degrés.

- seulement A : « moteur » EQUIPEMENT
- seulement B : « atelier » SITE ; « machine » EQUIPEMENT
- mots : atelier (O / SITE) ; moteur (EQUIPEMENT / O) ; machine (O / EQUIPEMENT)
- décision : 

### tun_ali_01_p004 (arabizi, 13 mots en désaccord)

> Lella Amel mel qualité t7eb ta3ref 9adech el wa9te 7atet fi el production, 9alelha el chef: 4 sa3at w el rebut zed 12%.

- seulement A : « el wa9te 7atet fi el production » INDICATEUR ; « 4 sa3at » INDICATEUR ; « rebut zed 12% » INDICATEUR
- seulement B : « qualité » INDICATEUR ; « production » INDICATEUR ; « el chef » PERSONNE ; « 4 sa3at » CONTRAINTE ; « rebut » PROCESSUS ; « 12% » INDICATEUR
- mots : qualité (O / INDICATEUR) ; el (INDICATEUR / O) ; wa9te (INDICATEUR / O) ; 7 (INDICATEUR / O) ; atet (INDICATEUR / O) ; fi (INDICATEUR / O) ; el (INDICATEUR / O) ; el (O / PERSONNE) ; chef (O / PERSONNE) ; 4 (INDICATEUR / CONTRAINTE) ; sa3at (INDICATEUR / CONTRAINTE) ; rebut (INDICATEUR / PROCESSUS) ; zed (INDICATEUR / O)
- décision : 

### tun_ali_02_p000 (arabe, 4 mots en désaccord)

> الماكينة متاع الحقن طاحت من الصباح، عندها عطب صغير وما تنجمش تكمل الكوموند. عيّطت على السي مراد على 71 234 567 وقاللي جاي.

- seulement A : —
- seulement B : « طاحت من الصباح » PROCESSUS ; « الكوموند » PRODUIT
- mots : طاحت (O / PROCESSUS) ; من (O / PROCESSUS) ; الصباح، (O / PROCESSUS) ; الكوموند (O / PRODUIT)
- décision : 

### tun_ali_02_p001 (arabe, 8 mots en désaccord)

> شركة بلاستيك صفاقس، اللوط L-2024-118، الماكينة المرجع KM-450 فيها اهتزاز كبير، لازم نحطّوا الكوموند قبل الجمعة.

- seulement A : « L-2024-118 » DONNEE_SENSIBLE ; « KM-450 » EQUIPEMENT
- seulement B : « اللوط L-2024-118 » DONNEE_SENSIBLE ; « الماكينة المرجع KM-450 » EQUIPEMENT ; « اهتزاز كبير » INDICATEUR ; « الكوموند » PRODUIT ; « قبل الجمعة » CONTRAINTE
- mots : اللوط (O / DONNEE_SENSIBLE) ; الماكينة (O / EQUIPEMENT) ; المرجع (O / EQUIPEMENT) ; اهتزاز (O / INDICATEUR) ; كبير، (O / INDICATEUR) ; الكوموند (O / PRODUIT) ; قبل (O / CONTRAINTE) ; الجمعة (O / CONTRAINTE)
- décision : 

### tun_ali_02_p002 (arabe, 6 mots en désaccord)

> الميل متاع الشاف: mourad.benali@plastique-sfax.tn، قاللي الإنتاج تحت 60% والديلي متاع الحريف شركة دلتا في تونس قريب يكون في الخطر.

- seulement A : « الإنتاج تحت 60% » INDICATEUR
- seulement B : « الإنتاج » PROCESSUS ; « 60% » INDICATEUR ; « والديلي » CONTRAINTE ; « الحريف » ORG ; « في الخطر » CONTRAINTE
- mots : الإنتاج (INDICATEUR / PROCESSUS) ; تحت (INDICATEUR / O) ; والديلي (O / CONTRAINTE) ; الحريف (O / ORG) ; في (O / CONTRAINTE) ; الخطر (O / CONTRAINTE)
- décision : 

### tun_ali_02_p003 (arabe, 3 mots en désaccord)

> في الأتولييه ZI Poudriere 2، التقني علي الطرابلسي قال الموتور متاع الماكينة عندو حرارة عالية، حاجة زايدة على 85 درجة.

- seulement A : « علي الطرابلسي » PERSONNE
- seulement B : « الأتولييه » SITE ; « التقني علي الطرابلسي » PERSONNE ; « الماكينة » EQUIPEMENT
- mots : الأتولييه (O / SITE) ; التقني (O / PERSONNE) ; الماكينة (O / EQUIPEMENT)
- décision : 

### tun_ali_02_p004 (arabe, 8 mots en désaccord)

> لالّة أمل من الجودة تحب تعرف قدّاش الوقت حطّت في الإنتاج، قاللها الشاف: 4 سوايع والريبو زاد 12%.

- seulement A : « الوقت حطّت في الإنتاج » INDICATEUR ; « ريبو زاد 12% » INDICATEUR
- seulement B : « الجودة » PROCESSUS ; « الإنتاج » PROCESSUS ; « الشاف » PERSONNE ; « والريبو » PROCESSUS ; « 12% » INDICATEUR
- mots : الجودة (O / PROCESSUS) ; الوقت (INDICATEUR / O) ; حطّت (INDICATEUR / O) ; في (INDICATEUR / O) ; الإنتاج، (INDICATEUR / PROCESSUS) ; الشاف (O / PERSONNE) ; والريبو (INDICATEUR / PROCESSUS) ; زاد (INDICATEUR / O)
- décision : 

### tun_ali_03_p000 (arabizi, 6 mots en désaccord)

> Sté Métal Tunis, el fournisseur Sté Acier Nord 3andou prix 2.450 DT/kg, ama 9alli lazem nzidou 8% 3al commande el jeya. Chnowa ra2yek Si Hatem?

- seulement A : « 2.450 DT/kg » DONNEE_SENSIBLE
- seulement B : « fournisseur » ORG ; « 2.450 DT/kg » INDICATEUR ; « commande » PRODUIT
- mots : fournisseur (O / ORG) ; 2.450 (DONNEE_SENSIBLE / INDICATEUR) ; DT (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; kg (DONNEE_SENSIBLE / INDICATEUR) ; commande (O / PRODUIT)
- décision : 

### tun_ali_03_p001 (arabizi, 7 mots en désaccord)

> n7eb nnegocier m3a Si Hatem mel Sté Acier Nord 3al prix mte3 el lot 450 tonnes, houwa 3ared 2.380 DT/kg w e7na n7ebbou 2.250.

- seulement A : « 450 tonnes » PRODUIT ; « 2.380 DT/kg » DONNEE_SENSIBLE ; « 2.250 » DONNEE_SENSIBLE
- seulement B : « negocier » PROCESSUS ; « lot 450 tonnes » PRODUIT ; « 2.380 DT/kg » INDICATEUR ; « 2.250 » INDICATEUR
- mots : nnegocier (O / PROCESSUS) ; lot (O / PRODUIT) ; 2.380 (DONNEE_SENSIBLE / INDICATEUR) ; DT (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; kg (DONNEE_SENSIBLE / INDICATEUR) ; 2.250 (DONNEE_SENSIBLE / INDICATEUR)
- décision : 

### tun_ali_03_p002 (arabizi, 12 mots en désaccord)

> mail mte3 el fournisseur: hatem.gharbi@acier-nord.tn, 9al el delai 15 joum w el prix yesker 3al 2.500 DT/kg 3al commande 9bal 30/11.

- seulement A : « 2.500 DT/kg » DONNEE_SENSIBLE
- seulement B : « el fournisseur » PERSONNE ; « el delai » CONTRAINTE ; « 2.500 DT/kg » INDICATEUR ; « commande » PRODUIT ; « 30/11 » CONTRAINTE
- mots : el (O / PERSONNE) ; fournisseur (O / PERSONNE) ; el (O / CONTRAINTE) ; delai (O / CONTRAINTE) ; 2.500 (DONNEE_SENSIBLE / INDICATEUR) ; DT (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; kg (DONNEE_SENSIBLE / INDICATEUR) ; commande (O / PRODUIT) ; 30 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 11 (O / CONTRAINTE)
- décision : 

### tun_ali_03_p003 (arabizi, 14 mots en désaccord)

> fi ZI Ben Arous, el conteneur mte3 el fer 3andou 450 tonnes, el fournisseur y7eb yzid 8% 3al prix 9dim, 3andna contrainte budget 120k DT.

- seulement A : « 450 tonnes » PRODUIT ; « contrainte budget 120k DT » CONTRAINTE
- seulement B : « conteneur mte3 el fer » EQUIPEMENT ; « 450 tonnes » INDICATEUR ; « el fournisseur » ORG ; « prix 9dim » INDICATEUR ; « contrainte budget » CONTRAINTE ; « 120k DT » INDICATEUR
- mots : conteneur (O / EQUIPEMENT) ; mte3 (O / EQUIPEMENT) ; el (O / EQUIPEMENT) ; fer (O / EQUIPEMENT) ; 450 (PRODUIT / INDICATEUR) ; tonnes (PRODUIT / INDICATEUR) ; el (O / ORG) ; fournisseur (O / ORG) ; prix (O / INDICATEUR) ; 9 (O / INDICATEUR) ; dim (O / INDICATEUR) ; 120 (CONTRAINTE / INDICATEUR) ; k (CONTRAINTE / INDICATEUR) ; DT (CONTRAINTE / INDICATEUR)
- décision : 

### tun_ali_03_p004 (arabizi, 7 mots en désaccord)

> Lella Sonia mel achats 9alet lazem n9assou el prix 3al 2.300 DT/kg, w si non n7awlou 3al fournisseur Sté Metal Sousse fi Sousse.

- seulement A : « 2.300 DT/kg » DONNEE_SENSIBLE
- seulement B : « achats » PROCESSUS ; « prix » INDICATEUR ; « 2.300 DT/kg » INDICATEUR ; « fournisseur » ORG
- mots : achats (O / PROCESSUS) ; prix (O / INDICATEUR) ; 2.300 (DONNEE_SENSIBLE / INDICATEUR) ; DT (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; kg (DONNEE_SENSIBLE / INDICATEUR) ; fournisseur (O / ORG)
- décision : 

### tun_ali_04_p000 (arabe, 7 mots en désaccord)

> شركة معادن تونس، المورّد شركة فولاذ الشمال عندو بري 2.450 دينار/كغ، أما قاللي لازم نزيدو 8% على الكوموند الجاية. شنوّة رأيك سي حاتم؟

- seulement A : « 2.450 دينار/كغ » DONNEE_SENSIBLE
- seulement B : « المورّد » ORG ; « 2.450 دينار/كغ » INDICATEUR ; « الكوموند الجاية » PRODUIT
- mots : المورّد (O / ORG) ; 2.450 (DONNEE_SENSIBLE / INDICATEUR) ; دينار (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; كغ، (DONNEE_SENSIBLE / INDICATEUR) ; الكوموند (O / PRODUIT) ; الجاية (O / PRODUIT)
- décision : 

### tun_ali_04_p001 (arabe, 7 mots en désaccord)

> نحب نتفاوض مع سي حاتم من شركة فولاذ الشمال على بري اللوط 450 طن، هو عارض 2.380 دينار/كغ واحنا نحبّو 2.250.

- seulement A : « 450 طن » PRODUIT ; « 2.380 دينار/كغ » DONNEE_SENSIBLE ; « 2.250 » DONNEE_SENSIBLE
- seulement B : « نتفاوض » PROCESSUS ; « اللوط 450 طن » PRODUIT ; « 2.380 دينار/كغ » INDICATEUR ; « 2.250 » INDICATEUR
- mots : نتفاوض (O / PROCESSUS) ; اللوط (O / PRODUIT) ; 2.380 (DONNEE_SENSIBLE / INDICATEUR) ; دينار (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; كغ (DONNEE_SENSIBLE / INDICATEUR) ; 2.250 (DONNEE_SENSIBLE / INDICATEUR)
- décision : 

### tun_ali_04_p002 (arabe, 9 mots en désaccord)

> الميل متاع المورّد: hatem.gharbi@acier-nord.tn، قال الديلي 15 يوم والبري يسكر على 2.500 دينار/كغ على الكوموند قبل 30/11.

- seulement A : « 15 يوم » INDICATEUR ; « 2.500 دينار/كغ » DONNEE_SENSIBLE
- seulement B : « المورّد » ORG ; « الديلي 15 يوم » CONTRAINTE ; « 2.500 دينار/كغ » INDICATEUR ; « الكوموند » PRODUIT
- mots : المورّد (O / ORG) ; الديلي (O / CONTRAINTE) ; 15 (INDICATEUR / CONTRAINTE) ; يوم (INDICATEUR / CONTRAINTE) ; 2.500 (DONNEE_SENSIBLE / INDICATEUR) ; دينار (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; كغ (DONNEE_SENSIBLE / INDICATEUR) ; الكوموند (O / PRODUIT)
- décision : 

### tun_ali_04_p003 (arabe, 11 mots en désaccord)

> في ZI بن عروس، الكونتينر متاع الحديد عندو 450 طن، المورّد يحب يزيد 8% على البري القديم، عندنا قيد ميزانية 120 ألف دينار.

- seulement A : « 450 طن » PRODUIT ; « قيد ميزانية 120 ألف دينار » CONTRAINTE
- seulement B : « الكونتينر متاع الحديد » EQUIPEMENT ; « 450 طن » INDICATEUR ; « المورّد » ORG ; « البري القديم » INDICATEUR ; « قيد ميزانية » CONTRAINTE ; « 120 ألف دينار » INDICATEUR
- mots : الكونتينر (O / EQUIPEMENT) ; متاع (O / EQUIPEMENT) ; الحديد (O / EQUIPEMENT) ; 450 (PRODUIT / INDICATEUR) ; طن، (PRODUIT / INDICATEUR) ; المورّد (O / ORG) ; البري (O / INDICATEUR) ; القديم، (O / INDICATEUR) ; 120 (CONTRAINTE / INDICATEUR) ; ألف (CONTRAINTE / INDICATEUR) ; دينار (CONTRAINTE / INDICATEUR)
- décision : 

### tun_ali_04_p004 (arabe, 9 mots en désaccord)

> لالّة سنية من المشتريات قالت لازم ننقصو البري على 2.300 دينار/كغ، وإلا نتحوّلو على المورّد شركة معادن سوسة في سوسة.

- seulement A : « 2.300 دينار/كغ » DONNEE_SENSIBLE
- seulement B : « المشتريات » PROCESSUS ; « البري » INDICATEUR ; « 2.300 دينار/كغ » INDICATEUR ; « إلا نتحوّلو » PROCESSUS ; « المورّد » ORG
- mots : المشتريات (O / PROCESSUS) ; البري (O / INDICATEUR) ; 2.300 (DONNEE_SENSIBLE / INDICATEUR) ; دينار (DONNEE_SENSIBLE / INDICATEUR) ; / (DONNEE_SENSIBLE / INDICATEUR) ; كغ، (DONNEE_SENSIBLE / INDICATEUR) ; وإلا (O / PROCESSUS) ; نتحوّلو (O / PROCESSUS) ; المورّد (O / ORG)
- décision : 

### tun_ali_05_p000 (arabizi, 3 mots en désaccord)

> Sté Agro Sfax, el client Sté Marché Tunis 9al el livraison mte3 lot L-2024-207 t3atlet 5 joum, w el produit 3andou 3% défaut. 3ayetli 3al 98 765 432.

- seulement A : « L-2024-207 » DONNEE_SENSIBLE
- seulement B : « livraison » PROCESSUS ; « lot L-2024-207 » DONNEE_SENSIBLE ; « produit » PRODUIT
- mots : livraison (O / PROCESSUS) ; lot (O / DONNEE_SENSIBLE) ; produit (O / PRODUIT)
- décision : 

### tun_ali_05_p001 (arabizi, 6 mots en désaccord)

> mail mte3 el client: client@marche-tunis.tn, 9al el lot L-2024-207 mte3 el tomate 3andou 12% défaut w y7eb remboursement 4.500 DT.

- seulement A : « L-2024-207 » DONNEE_SENSIBLE ; « 4.500 DT » DONNEE_SENSIBLE
- seulement B : « el client » PERSONNE ; « lot L-2024-207 » DONNEE_SENSIBLE ; « remboursement » PROCESSUS ; « 4.500 DT » INDICATEUR
- mots : el (O / PERSONNE) ; client (O / PERSONNE) ; lot (O / DONNEE_SENSIBLE) ; remboursement (O / PROCESSUS) ; 4.500 (DONNEE_SENSIBLE / INDICATEUR) ; DT (DONNEE_SENSIBLE / INDICATEUR)
- décision : 

### tun_ali_05_p002 (arabizi, 5 mots en désaccord)

> fi ZI Thyna, el camion mte3 el livraison t3attel 3al frontière 3 jours, el client Sté Marché Tunis y7eb y9ass el commande 9al 30% pénalité.

- seulement A : « camion » EQUIPEMENT ; « Sté Marché Tunis » ORG
- seulement B : « camion mte3 el livraison » EQUIPEMENT ; « el client Sté Marché Tunis » ORG
- mots : mte3 (O / EQUIPEMENT) ; el (O / EQUIPEMENT) ; livraison (O / EQUIPEMENT) ; el (O / ORG) ; client (O / ORG)
- décision : 

### tun_ali_05_p003 (arabizi, 10 mots en désaccord)

> Si Nabil mel service client 9al el lot L-2024-207 wasel n9ess 40 carton w el qualité mte3 el produit mahich behia, 3ayet 3al 98 765 432.

- seulement A : « L-2024-207 » DONNEE_SENSIBLE ; « 40 carton » INDICATEUR
- seulement B : « service client » ORG ; « lot L-2024-207 » DONNEE_SENSIBLE ; « n9ess 40 carton » INDICATEUR ; « qualité mte3 el produit mahich behia » INDICATEUR
- mots : service (O / ORG) ; client (O / ORG) ; lot (O / DONNEE_SENSIBLE) ; n9ess (O / INDICATEUR) ; qualité (O / INDICATEUR) ; mte3 (O / INDICATEUR) ; el (O / INDICATEUR) ; produit (O / INDICATEUR) ; mahich (O / INDICATEUR) ; behia (O / INDICATEUR)
- décision : 

### tun_ali_05_p004 (arabizi, 11 mots en désaccord)

> Lella Rim 9alet el client Sté Marché Tunis 3andou contrat C-2024-88, w el retard 5 joum 3al delai, lazem n3tiw remise 5% walla nkhesrou el client.

- seulement A : « Sté Marché Tunis » ORG ; « C-2024-88 » DONNEE_SENSIBLE ; « 5 joum » INDICATEUR ; « 5% » INDICATEUR
- seulement B : « client Sté Marché Tunis » ORG ; « contrat C-2024-88 » DONNEE_SENSIBLE ; « retard 5 joum » INDICATEUR ; « 3al delai » CONTRAINTE ; « remise 5% » CONTRAINTE ; « nkhesrou el client » CONTRAINTE
- mots : client (O / ORG) ; contrat (O / DONNEE_SENSIBLE) ; retard (O / INDICATEUR) ; 3 (O / CONTRAINTE) ; al (O / CONTRAINTE) ; delai (O / CONTRAINTE) ; remise (O / CONTRAINTE) ; 5% (INDICATEUR / CONTRAINTE) ; nkhesrou (O / CONTRAINTE) ; el (O / CONTRAINTE) ; client (O / CONTRAINTE)
- décision : 

### tun_ali_06_p000 (arabe, 7 mots en désaccord)

> شركة أغرو صفاقس، الحريف شركة سوق تونس قال الديليفري متاع اللوط L-2024-207 تعطّل 5 أيام، والمنتوج عندو 3% عيب. عيّطلي على 98 765 432.

- seulement A : « شركة سوق تونس » ORG ; « L-2024-207 » DONNEE_SENSIBLE ; « 5 أيام » INDICATEUR
- seulement B : « الديليفري » PROCESSUS ; « اللوط L-2024-207 » DONNEE_SENSIBLE ; « تعطّل 5 أيام » INDICATEUR ; « والمنتوج » PRODUIT
- mots : شركة (ORG / O) ; سوق (ORG / O) ; تونس (ORG / O) ; الديليفري (O / PROCESSUS) ; اللوط (O / DONNEE_SENSIBLE) ; تعطّل (O / INDICATEUR) ; والمنتوج (O / PRODUIT)
- décision : 

### tun_ali_06_p001 (arabe, 5 mots en désaccord)

> الميل متاع الحريف: client@marche-tunis.tn، قال اللوط L-2024-207 متاع الطماطم عندو 12% عيب ويحب تعويض 4.500 دينار.

- seulement A : « L-2024-207 » DONNEE_SENSIBLE ; « 4.500 دينار » DONNEE_SENSIBLE
- seulement B : « الحريف » ORG ; « اللوط L-2024-207 » DONNEE_SENSIBLE ; « تعويض 4.500 دينار » CONTRAINTE
- mots : الحريف (O / ORG) ; اللوط (O / DONNEE_SENSIBLE) ; تعويض (O / CONTRAINTE) ; 4.500 (DONNEE_SENSIBLE / CONTRAINTE) ; دينار (DONNEE_SENSIBLE / CONTRAINTE)
- décision : 

### tun_ali_06_p002 (arabe, 7 mots en désaccord)

> في ZI ثينة، الكاميون متاع الديليفري تعطّل على الحدود 3 أيام، الحريف شركة سوق تونس يحب ينقص الكوموند قال 30% خطية.

- seulement A : « كاميون » EQUIPEMENT ; « 3 أيام » INDICATEUR
- seulement B : « الكاميون متاع الديليفري » EQUIPEMENT ; « تعطّل على الحدود 3 أيام » INDICATEUR ; « ينقص الكوموند » PROCESSUS
- mots : متاع (O / EQUIPEMENT) ; الديليفري (O / EQUIPEMENT) ; تعطّل (O / INDICATEUR) ; على (O / INDICATEUR) ; الحدود (O / INDICATEUR) ; ينقص (O / PROCESSUS) ; الكوموند (O / PROCESSUS)
- décision : 

### tun_ali_06_p003 (arabe, 13 mots en désaccord)

> سي نبيل من خدمة الحرفاء قال اللوط L-2024-207 وصل ناقص 40 كرتونة والجودة متاع المنتوج ماهيش باهية، عيّط على 98 765 432.

- seulement A : « L-2024-207 » DONNEE_SENSIBLE ; « 40 كرتونة » INDICATEUR ; « 98 765 432 » DONNEE_SENSIBLE
- seulement B : « خدمة الحرفاء » ORG ; « اللوط L-2024-207 » DONNEE_SENSIBLE ; « ناقص 40 كرتونة » INDICATEUR ; « الجودة متاع المنتوج ماهيش باهية » INDICATEUR ; « عيّط » PROCESSUS ; « 98 765 432 » PROCESSUS
- mots : خدمة (O / ORG) ; الحرفاء (O / ORG) ; اللوط (O / DONNEE_SENSIBLE) ; ناقص (O / INDICATEUR) ; والجودة (O / INDICATEUR) ; متاع (O / INDICATEUR) ; المنتوج (O / INDICATEUR) ; ماهيش (O / INDICATEUR) ; باهية، (O / INDICATEUR) ; عيّط (O / PROCESSUS) ; 98 (DONNEE_SENSIBLE / PROCESSUS) ; 765 (DONNEE_SENSIBLE / PROCESSUS) ; 432 (DONNEE_SENSIBLE / PROCESSUS)
- décision : 

### tun_ali_06_p004 (arabe, 7 mots en désaccord)

> لالّة ريم قالت الحريف شركة سوق تونس عندو كونترا C-2024-88، والتأخير 5 أيام على الديلي، لازم نعطيو تخفيض 5% وإلا نخسرو الحريف.

- seulement A : « C-2024-88 » DONNEE_SENSIBLE ; « 5 أيام » INDICATEUR ; « 5% » INDICATEUR
- seulement B : « كونترا C-2024-88 » DONNEE_SENSIBLE ; « التأخير 5 أيام » INDICATEUR ; « الديلي » CONTRAINTE ; « تخفيض 5% » CONTRAINTE ; « نخسرو الحريف » CONTRAINTE
- mots : كونترا (O / DONNEE_SENSIBLE) ; والتأخير (O / INDICATEUR) ; الديلي، (O / CONTRAINTE) ; تخفيض (O / CONTRAINTE) ; 5% (INDICATEUR / CONTRAINTE) ; نخسرو (O / CONTRAINTE) ; الحريف (O / CONTRAINTE)
- décision : 

### tun_ali_07_p000 (arabizi, 4 mots en désaccord)

> compte rendu réunion qualité mte3 Sté Textile Monastir, el taux de rebut wasel 7.2% fi chhar novembre, w el audit ISO 9001 mazel 3andna 3 non-conformités.

- seulement A : —
- seulement B : « réunion qualité » PROCESSUS ; « chhar novembre » CONTRAINTE
- mots : réunion (O / PROCESSUS) ; qualité (O / PROCESSUS) ; chhar (O / CONTRAINTE) ; novembre (O / CONTRAINTE)
- décision : 

### tun_ali_07_p001 (arabizi, 6 mots en désaccord)

> fi ZI Ksar Hellal, Si Karim 9al el machine te3 el tissage 3andha 12% rebut 3al lot T-2024-55, lazem plan d'action 9bal 15/12.

- seulement A : « T-2024-55 » DONNEE_SENSIBLE
- seulement B : « lot T-2024-55 » DONNEE_SENSIBLE ; « 9bal 15/12 » CONTRAINTE
- mots : lot (O / DONNEE_SENSIBLE) ; 9 (O / CONTRAINTE) ; bal (O / CONTRAINTE) ; 15 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_07_p002 (arabizi, 1 mots en désaccord)

> mail mte3 Lella Ines: ines.bouaziz@textile-monastir.tn, 9alet el audit ISO interne 3andou 3 non-conformités, w el taux de rebut 7.2% 3ali 3al objectif 5%.

- seulement A : « 5% » CONTRAINTE
- seulement B : « objectif 5% » CONTRAINTE
- mots : objectif (O / CONTRAINTE)
- décision : 

### tun_ali_07_p003 (arabizi, 9 mots en désaccord)

> el réunion mte3 qualité 9al el rebut wasel 7.2% w el production 3andha 8500 pièce/jour, lazem n9assou el rebut l 5% 9bal el audit 20/12.

- seulement A : « rebut wasel 7.2% » INDICATEUR
- seulement B : « réunion mte3 qualité » PROCESSUS ; « 7.2% » INDICATEUR ; « audit 20/12 » CONTRAINTE
- mots : réunion (O / PROCESSUS) ; mte3 (O / PROCESSUS) ; qualité (O / PROCESSUS) ; rebut (INDICATEUR / O) ; wasel (INDICATEUR / O) ; audit (O / CONTRAINTE) ; 20 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_07_p004 (arabizi, 4 mots en désaccord)

> Si Karim 9al el machine te3 el couture 3andha s5ana 95 degrés w el rebut zed 2%, lazem maintenance 9bal el audit ISO fi Sté Textile Monastir.

- seulement A : « s5ana 95 degrés » INDICATEUR
- seulement B : « 95 degrés » INDICATEUR ; « maintenance » PROCESSUS ; « audit ISO » CONTRAINTE
- mots : s5ana (INDICATEUR / O) ; maintenance (O / PROCESSUS) ; audit (O / CONTRAINTE) ; ISO (O / CONTRAINTE)
- décision : 

### tun_ali_08_p000 (arabe, 8 mots en désaccord)

> تقرير اجتماع الجودة متاع شركة نسيج المنستير، نسبة الريبو وصلت 7.2% في شهر نوفمبر، والأوديت ISO 9001 مازل عندنا 3 عدم مطابقة.

- seulement A : « نسبة الريبو وصلت 7.2% » INDICATEUR ; « ISO 9001 » PROCESSUS
- seulement B : « اجتماع الجودة » PROCESSUS ; « 7.2% » INDICATEUR ; « شهر نوفمبر » CONTRAINTE ; « الأوديت ISO 9001 » PROCESSUS
- mots : اجتماع (O / PROCESSUS) ; الجودة (O / PROCESSUS) ; نسبة (INDICATEUR / O) ; الريبو (INDICATEUR / O) ; وصلت (INDICATEUR / O) ; شهر (O / CONTRAINTE) ; نوفمبر، (O / CONTRAINTE) ; والأوديت (O / PROCESSUS)
- décision : 

### tun_ali_08_p001 (arabe, 6 mots en désaccord)

> في ZI قصر هلال، سي كريم قال الماكينة متاع النسيج فيها 12% ريبو على اللوط T-2024-55، لازم خطة عمل قبل 15/12.

- seulement A : « سي كريم » PERSONNE ; « الماكينة متاع النسيج » EQUIPEMENT
- seulement B : « كريم » PERSONNE ; « النسيج » EQUIPEMENT ; « 15/12 » CONTRAINTE
- mots : سي (PERSONNE / O) ; الماكينة (EQUIPEMENT / O) ; متاع (EQUIPEMENT / O) ; 15 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_08_p002 (arabe, 4 mots en désaccord)

> الميل متاع لالّة إيناس: ines.bouaziz@textile-monastir.tn، قالت الأوديت ISO الداخلي عندو 3 عدم مطابقة، ونسبة الريبو 7.2% عالية على الهدف 5%.

- seulement A : « لالّة إيناس » PERSONNE ; « نسبة الريبو 7.2% » INDICATEUR ; « 5% » CONTRAINTE
- seulement B : « إيناس » PERSONNE ; « 7.2% » INDICATEUR ; « الهدف 5% » CONTRAINTE
- mots : لالّة (PERSONNE / O) ; ونسبة (INDICATEUR / O) ; الريبو (INDICATEUR / O) ; الهدف (O / CONTRAINTE)
- décision : 

### tun_ali_08_p003 (arabe, 8 mots en désaccord)

> الاجتماع متاع الجودة قال الريبو وصل 7.2% والإنتاج عندو 8500 قطعة/يوم، لازم ننقصو الريبو ل 5% قبل الأوديت 20/12.

- seulement A : « الريبو وصل 7.2% » INDICATEUR ; « الإنتاج عندو 8500 قطعة/يوم » INDICATEUR
- seulement B : « الجودة » PROCESSUS ; « 7.2% » INDICATEUR ; « 8500 قطعة/يوم » INDICATEUR ; « 20/12 » CONTRAINTE
- mots : الجودة (O / PROCESSUS) ; الريبو (INDICATEUR / O) ; وصل (INDICATEUR / O) ; والإنتاج (INDICATEUR / O) ; عندو (INDICATEUR / O) ; 20 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_08_p004 (arabe, 7 mots en désaccord)

> سي كريم قال الماكينة متاع الخياطة عندها حرارة 95 درجة والريبو زاد 2%، لازم صيانة قبل الأوديت ISO في شركة نسيج المنستير.

- seulement A : « سي كريم » PERSONNE ; « حرارة 95 درجة » INDICATEUR ; « ريبو زاد 2% » INDICATEUR
- seulement B : « كريم » PERSONNE ; « 95 درجة » INDICATEUR ; « 2% » INDICATEUR ; « صيانة » PROCESSUS ; « الأوديت ISO » CONTRAINTE
- mots : سي (PERSONNE / O) ; حرارة (INDICATEUR / O) ; والريبو (INDICATEUR / O) ; زاد (INDICATEUR / O) ; صيانة (O / PROCESSUS) ; الأوديت (O / CONTRAINTE) ; ISO (O / CONTRAINTE)
- décision : 

### tun_ali_09_p000 (arabizi, 8 mots en désaccord)

> Sté Mécanique Sousse, el taux d'absentéisme wasel 11% fi chhar novembre, w el heures sup zedou 320 sa3a 3al atelier.

- seulement A : « Sté Mécanique Sousse » ORG ; « taux d'absentéisme wasel 11% » INDICATEUR ; « heures sup zedou 320 sa3a » INDICATEUR
- seulement B : « Mécanique Sousse » ORG ; « 11% » INDICATEUR ; « 320 sa3a » INDICATEUR ; « atelier » SITE
- mots : Sté (ORG / O) ; taux (INDICATEUR / O) ; d'absentéisme (INDICATEUR / O) ; wasel (INDICATEUR / O) ; heures (INDICATEUR / O) ; sup (INDICATEUR / O) ; zedou (INDICATEUR / O) ; atelier (O / SITE)
- décision : 

### tun_ali_09_p001 (arabizi, 6 mots en désaccord)

> Si Fethi mel RH 9al el matricule 4471 3andou 8 jours absence fi chhar, w lazem entretien 9bal 10/12.

- seulement A : « Si Fethi » PERSONNE
- seulement B : « Fethi » PERSONNE ; « RH » ORG ; « entretien » PROCESSUS ; « 10/12 » CONTRAINTE
- mots : Si (PERSONNE / O) ; RH (O / ORG) ; entretien (O / PROCESSUS) ; 10 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_09_p002 (arabizi, 6 mots en désaccord)

> mail mte3 Lella Amel: amel.rh@mecanique-sousse.tn, 9alet el heures sup 320 sa3a fi novembre, w el budget 12.000 DT, lazem n9assou 15%.

- seulement A : « heures sup 320 sa3a » INDICATEUR ; « budget 12.000 DT » CONTRAINTE ; « 15% » INDICATEUR
- seulement B : « 320 sa3a » INDICATEUR ; « 12.000 DT » INDICATEUR ; « 15% » CONTRAINTE
- mots : heures (INDICATEUR / O) ; sup (INDICATEUR / O) ; budget (CONTRAINTE / O) ; 12.000 (CONTRAINTE / INDICATEUR) ; DT (CONTRAINTE / INDICATEUR) ; 15% (INDICATEUR / CONTRAINTE)
- décision : 

### tun_ali_09_p003 (arabizi, 5 mots en désaccord)

> fi ZI Sidi Abdelhamid, el atelier 3andou 45 3amel, 5 menhom absent 3 jours, el taux 11% 3ali 3al objectif 6%.

- seulement A : « 45 3amel » INDICATEUR ; « taux 11% » INDICATEUR ; « 6% » CONTRAINTE
- seulement B : « atelier » SITE ; « 3andou 45 3amel » INDICATEUR ; « 11% » INDICATEUR ; « objectif 6% » CONTRAINTE
- mots : atelier (O / SITE) ; 3 (O / INDICATEUR) ; andou (O / INDICATEUR) ; taux (INDICATEUR / O) ; objectif (O / CONTRAINTE)
- décision : 

### tun_ali_09_p004 (arabizi, 11 mots en désaccord)

> Si Fethi 9al el contrat C-2024-31 mte3 3amel fil atelier y7eb yzid heures sup, ama el budget mahouch kif kif, lazem décision 9bal el jom3a.

- seulement A : « Si Fethi » PERSONNE
- seulement B : « Fethi » PERSONNE ; « atelier » SITE ; « heures sup » PROCESSUS ; « el budget mahouch kif kif » CONTRAINTE ; « el jom3a » CONTRAINTE
- mots : Si (PERSONNE / O) ; atelier (O / SITE) ; heures (O / PROCESSUS) ; sup (O / PROCESSUS) ; el (O / CONTRAINTE) ; budget (O / CONTRAINTE) ; mahouch (O / CONTRAINTE) ; kif (O / CONTRAINTE) ; kif (O / CONTRAINTE) ; el (O / CONTRAINTE) ; jom3a (O / CONTRAINTE)
- décision : 

### tun_ali_10_p000 (arabe, 7 mots en désaccord)

> شركة ميكانيك سوسة، نسبة الغياب وصلت 11% في شهر نوفمبر، والساعات الإضافية زادو 320 ساعة على الأتولييه.

- seulement A : « نسبة الغياب وصلت 11% » INDICATEUR ; « ساعات الإضافية زادو 320 ساعة » INDICATEUR
- seulement B : « 11% » INDICATEUR ; « 320 ساعة » INDICATEUR ; « الأتولييه » SITE
- mots : نسبة (INDICATEUR / O) ; الغياب (INDICATEUR / O) ; وصلت (INDICATEUR / O) ; والساعات (INDICATEUR / O) ; الإضافية (INDICATEUR / O) ; زادو (INDICATEUR / O) ; الأتولييه (O / SITE)
- décision : 

### tun_ali_10_p001 (arabe, 8 mots en désaccord)

> سي فتحي من الموارد البشرية قال الماتريكول 4471 عندو 8 أيام غياب في الشهر، ولازم مقابلة قبل 10/12.

- seulement A : « سي فتحي » PERSONNE ; « 4471 » DONNEE_SENSIBLE
- seulement B : « فتحي » PERSONNE ; « الموارد البشرية » ORG ; « الماتريكول 4471 » DONNEE_SENSIBLE ; « مقابلة » PROCESSUS ; « 10/12 » CONTRAINTE
- mots : سي (PERSONNE / O) ; الموارد (O / ORG) ; البشرية (O / ORG) ; الماتريكول (O / DONNEE_SENSIBLE) ; مقابلة (O / PROCESSUS) ; 10 (O / CONTRAINTE) ; / (O / CONTRAINTE) ; 12 (O / CONTRAINTE)
- décision : 

### tun_ali_10_p002 (arabe, 6 mots en désaccord)

> الميل متاع لالّة أمل: amel.rh@mecanique-sousse.tn، قالت الساعات الإضافية 320 ساعة في نوفمبر، والميزانية 12.000 دينار، لازم ننقصو 15%.

- seulement A : « لالّة أمل » PERSONNE ; « ساعات الإضافية 320 ساعة » INDICATEUR ; « 12.000 دينار » CONTRAINTE ; « 15% » INDICATEUR
- seulement B : « أمل » PERSONNE ; « 320 ساعة » INDICATEUR ; « 12.000 دينار » INDICATEUR ; « 15% » CONTRAINTE
- mots : لالّة (PERSONNE / O) ; الساعات (INDICATEUR / O) ; الإضافية (INDICATEUR / O) ; 12.000 (CONTRAINTE / INDICATEUR) ; دينار، (CONTRAINTE / INDICATEUR) ; 15% (INDICATEUR / CONTRAINTE)
- décision : 

### tun_ali_10_p003 (arabe, 3 mots en désaccord)

> في ZI سيدي عبد الحميد، الأتولييه عندو 45 عامل، 5 منهم غايبين 3 أيام، النسبة 11% عالية على الهدف 6%.

- seulement A : « 5 منهم غايبين 3 أيام » INDICATEUR ; « 6% » CONTRAINTE
- seulement B : « الأتولييه » SITE ; « 5 منهم » INDICATEUR ; « 3 أيام » INDICATEUR ; « الهدف 6% » CONTRAINTE
- mots : الأتولييه (O / SITE) ; غايبين (INDICATEUR / O) ; الهدف (O / CONTRAINTE)
- décision : 

### tun_ali_10_p004 (arabe, 9 mots en désaccord)

> سي فتحي قال الكونترا C-2024-31 متاع عامل في الأتولييه يحب يزيد ساعات إضافية، أما الميزانية ماهيش كيف كيف، لازم قرار قبل الجمعة.

- seulement A : « C-2024-31 » DONNEE_SENSIBLE
- seulement B : « الكونترا C-2024-31 » DONNEE_SENSIBLE ; « عامل » PERSONNE ; « الأتولييه » SITE ; « ساعات إضافية » PROCESSUS ; « الميزانية » CONTRAINTE ; « قرار » PROCESSUS ; « قبل الجمعة » CONTRAINTE
- mots : الكونترا (O / DONNEE_SENSIBLE) ; عامل (O / PERSONNE) ; الأتولييه (O / SITE) ; ساعات (O / PROCESSUS) ; إضافية، (O / PROCESSUS) ; الميزانية (O / CONTRAINTE) ; قرار (O / PROCESSUS) ; قبل (O / CONTRAINTE) ; الجمعة (O / CONTRAINTE)
- décision : 

### tun_ali_11_p000 (arabizi, 4 mots en désaccord)

> Sté Chimie Gabes, ana el stagiaire Yassine, 9yest el pH mte3 el produit lot G-2024-19 w l9it 8.4, normalement 7.0-7.5. N3ayet 3al Si Hichem 3al 22 334 455.

- seulement A : « Yassine » PERSONNE ; « G-2024-19 » DONNEE_SENSIBLE
- seulement B : « stagiaire Yassine » PERSONNE ; « pH » INDICATEUR ; « produit » PRODUIT ; « lot G-2024-19 » DONNEE_SENSIBLE
- mots : stagiaire (O / PERSONNE) ; pH (O / INDICATEUR) ; produit (O / PRODUIT) ; lot (O / DONNEE_SENSIBLE)
- décision : 

### tun_ali_11_p001 (arabizi, 9 mots en désaccord)

> mail mte3 Si Hichem: hichem.encadrant@chimie-gabes.tn, el mesure mte3 la viscosité lot G-2024-19 waslet 1200 cP, el spécification 900-1000 cP, lazem contrôle.

- seulement A : « viscosité lot G-2024-19 waslet 1200 cP » INDICATEUR ; « 900-1000 cP » CONTRAINTE
- seulement B : « mesure mte3 la viscosité » PROCESSUS ; « lot G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR ; « spécification 900-1000 cP » CONTRAINTE ; « contrôle » PROCESSUS
- mots : mesure (O / PROCESSUS) ; mte3 (O / PROCESSUS) ; la (O / PROCESSUS) ; viscosité (INDICATEUR / PROCESSUS) ; lot (INDICATEUR / DONNEE_SENSIBLE) ; G-2024-19 (INDICATEUR / DONNEE_SENSIBLE) ; waslet (INDICATEUR / O) ; spécification (O / CONTRAINTE) ; contrôle (O / PROCESSUS)
- décision : 

### tun_ali_11_p002 (arabizi, 7 mots en désaccord)

> fi laboratoire ZI Gabes, el stagiaire Yassine 9al el machine te3 el analyse 3andha erreur 0.3, w el mesure mte3 el densité 1.18 g/cm3.

- seulement A : « densité 1.18 g/cm3 » INDICATEUR
- seulement B : « laboratoire » SITE ; « stagiaire » PERSONNE ; « el mesure mte3 el densité » PROCESSUS ; « 1.18 g/cm3 » INDICATEUR
- mots : laboratoire (O / SITE) ; stagiaire (O / PERSONNE) ; el (O / PROCESSUS) ; mesure (O / PROCESSUS) ; mte3 (O / PROCESSUS) ; el (O / PROCESSUS) ; densité (INDICATEUR / PROCESSUS)
- décision : 

### tun_ali_11_p003 (arabizi, 3 mots en désaccord)

> Si Hichem 9al el rapport mte3 el stagiaire lazem ykoun fih 5 mesures 3al lot G-2024-19, w el valeur mte3 el température 78 degrés 3al réacteur R-2.

- seulement A : « G-2024-19 » DONNEE_SENSIBLE
- seulement B : « rapport » PROCESSUS ; « stagiaire » PERSONNE ; « lot G-2024-19 » DONNEE_SENSIBLE
- mots : rapport (O / PROCESSUS) ; stagiaire (O / PERSONNE) ; lot (O / DONNEE_SENSIBLE)
- décision : 

### tun_ali_11_p004 (arabizi, 12 mots en désaccord)

> Lella Salma mel labo 9alet el mesure mte3 el pH 8.4 mahich fi spécification, lazem n3awdou el analyse 3al lot G-2024-19 9bal el jom3a.

- seulement A : « pH 8.4 » INDICATEUR ; « G-2024-19 » DONNEE_SENSIBLE
- seulement B : « labo » ORG ; « mesure mte3 el pH » PROCESSUS ; « 8.4 » INDICATEUR ; « spécification » CONTRAINTE ; « analyse » PROCESSUS ; « lot G-2024-19 » DONNEE_SENSIBLE ; « 9bal el jom3a » CONTRAINTE
- mots : labo (O / ORG) ; mesure (O / PROCESSUS) ; mte3 (O / PROCESSUS) ; el (O / PROCESSUS) ; pH (INDICATEUR / PROCESSUS) ; spécification (O / CONTRAINTE) ; analyse (O / PROCESSUS) ; lot (O / DONNEE_SENSIBLE) ; 9 (O / CONTRAINTE) ; bal (O / CONTRAINTE) ; el (O / CONTRAINTE) ; jom3a (O / CONTRAINTE)
- décision : 

### tun_ali_12_p000 (arabe, 4 mots en désaccord)

> شركة كيمياء قابس، أنا المتربّص ياسين، قست الـ pH متاع المنتوج لوط G-2024-19 ولقيت 8.4، عادي 7.0-7.5. نعيّط على سي هشام على 22 334 455.

- seulement A : « ياسين » PERSONNE ; « G-2024-19 » DONNEE_SENSIBLE
- seulement B : « المتربّص ياسين » PERSONNE ; « pH » INDICATEUR ; « المنتوج » PRODUIT ; « لوط G-2024-19 » DONNEE_SENSIBLE
- mots : المتربّص (O / PERSONNE) ; pH (O / INDICATEUR) ; المنتوج (O / PRODUIT) ; لوط (O / DONNEE_SENSIBLE)
- décision : 

### tun_ali_12_p001 (arabe, 8 mots en désaccord)

> الميل متاع سي هشام: hichem.encadrant@chimie-gabes.tn، القيس متاع اللزوجة لوط G-2024-19 وصل 1200 cP، المواصفة 900-1000 cP، لازم مراقبة.

- seulement A : « اللزوجة لوط G-2024-19 وصل 1200 cP » INDICATEUR ; « 900-1000 cP » CONTRAINTE
- seulement B : « القيس متاع اللزوجة » PROCESSUS ; « لوط G-2024-19 » DONNEE_SENSIBLE ; « 1200 cP » INDICATEUR ; « المواصفة 900-1000 cP » CONTRAINTE ; « مراقبة » PROCESSUS
- mots : القيس (O / PROCESSUS) ; متاع (O / PROCESSUS) ; اللزوجة (INDICATEUR / PROCESSUS) ; لوط (INDICATEUR / DONNEE_SENSIBLE) ; G-2024-19 (INDICATEUR / DONNEE_SENSIBLE) ; وصل (INDICATEUR / O) ; المواصفة (O / CONTRAINTE) ; مراقبة (O / PROCESSUS)
- décision : 

### tun_ali_12_p002 (arabe, 7 mots en désaccord)

> في مخبر ZI قابس، المتربّص ياسين قال الماكينة متاع التحليل عندها خطأ 0.3، والقيس متاع الكثافة 1.18 g/cm3.

- seulement A : « خطأ 0.3 » INDICATEUR ; « الكثافة 1.18 g/cm3 » INDICATEUR
- seulement B : « مخبر » ORG ; « المتربّص » PERSONNE ; « القيس متاع الكثافة » PROCESSUS ; « 1.18 g/cm3 » INDICATEUR
- mots : مخبر (O / ORG) ; المتربّص (O / PERSONNE) ; خطأ (INDICATEUR / O) ; 0.3 (INDICATEUR / O) ; والقيس (O / PROCESSUS) ; متاع (O / PROCESSUS) ; الكثافة (INDICATEUR / PROCESSUS)
- décision : 

### tun_ali_12_p003 (arabe, 4 mots en désaccord)

> سي هشام قال التقرير متاع المتربّص لازم يكون فيه 5 قياسات على اللوط G-2024-19، والقيمة متاع الحرارة 78 درجة على المفاعل R-2.

- seulement A : « G-2024-19 » DONNEE_SENSIBLE ; « المفاعل R-2 » EQUIPEMENT
- seulement B : « التقرير » PROCESSUS ; « المتربّص » PERSONNE ; « اللوط G-2024-19 » DONNEE_SENSIBLE ; « R-2 » EQUIPEMENT
- mots : التقرير (O / PROCESSUS) ; المتربّص (O / PERSONNE) ; اللوط (O / DONNEE_SENSIBLE) ; المفاعل (EQUIPEMENT / O)
- décision : 

### tun_ali_12_p004 (arabe, 7 mots en désaccord)

> لالّة سلمى من المخبر قالت القيس متاع الـ pH 8.4 ماهيش في المواصفة، لازم نعاودو التحليل على اللوط G-2024-19 قبل الجمعة.

- seulement A : « G-2024-19 » DONNEE_SENSIBLE
- seulement B : « المخبر » ORG ; « المواصفة » CONTRAINTE ; « التحليل » PROCESSUS ; « على اللوط G-2024-19 » DONNEE_SENSIBLE ; « قبل الجمعة » CONTRAINTE
- mots : المخبر (O / ORG) ; المواصفة، (O / CONTRAINTE) ; التحليل (O / PROCESSUS) ; على (O / DONNEE_SENSIBLE) ; اللوط (O / DONNEE_SENSIBLE) ; قبل (O / CONTRAINTE) ; الجمعة (O / CONTRAINTE)
- décision : 

