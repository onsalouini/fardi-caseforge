# CaseForge-Synth v4 : documents industriels synthétiques annotés (FR / AR / EN)

Ressource publiée au palier Platinum du projet 7 FARDI CaseForge (ESPRIM, module NLP, 2026-2027).
Responsable : Boutheina Rjab (lot A). Licence : CC BY 4.0 (voir `LICENSE.md`).

Elle contient 30 documents industriels **entièrement synthétiques**, découpés en 240 passages annotés en
entités nommées métier (9 types), avec, pour chaque document, une fiche pédagogique de référence.
Elle sert à entraîner ou évaluer un NER industriel multilingue et une anonymisation, sans aucune donnée
d'entreprise réelle.

## Contenu

| Fichier | Contenu |
| --- | --- |
| `data/passages.jsonl` | 240 passages : texte, entités (offsets caractères `start` / `end`, `label`), langue, format, secteur, métadonnées d'annotation |
| `data/passages.bio.jsonl` | les mêmes passages en tokens + étiquettes BIO |
| `data/passages.conll` | format CoNLL (un token par ligne, `token<TAB>étiquette`, ligne vide entre passages) |
| `data/documents.jsonl` | les 30 documents complets |
| `data/fiches.jsonl` | 30 fiches pédagogiques de référence (une par document), entités déjà remplacées par des pseudonymes |
| `data/metadonnees.csv` | langue, secteur, format, bruit, graine de génération par document |
| `guide_annotation.md` | guide d'annotation v2 du projet (définitions des 9 types, règles de frontières, règles arbitrées) |
| `stats.json` | statistiques calculées par le script |
| `MANIFEST.sha256` | empreintes SHA-256 des fichiers de données |

## Statistiques

| | Valeur |
| --- | --- |
| Documents / passages / entités | 30 / 240 / 678 |
| Langues (passages) | FR 80 · EN 80 · AR 69 · mixte 11 |
| Formats | tableau de suivi 64 · rapport 8D 64 · liste d'actions 56 · formulaire d'audit 56 |
| Secteurs | câblage 56 · textile 56 · plasturgie 48 · agroalimentaire 32 · pharma 24 · mécanique 24 |

| Type d'entité | Occurrences |
| --- | --- |
| DONNEE_SENSIBLE | 136 |
| EQUIPEMENT | 112 |
| PERSONNE | 106 |
| INDICATEUR | 90 |
| PROCESSUS | 75 |
| CONTRAINTE | 60 |
| SITE | 37 |
| ORG | 32 |
| PRODUIT | 30 |

## Comment les données ont été produites

- **Génération** : script `caseforge/gold/generer_v4.py` (graine 2027), à partir de gabarits
  (`gabarits_v4.py`) et de lexiques de noms fictifs (`lexiques_v4.py`). Les lexiques et gabarits ont été
  proposés avec un assistant IA et relus par Boutheina (déclaré dans `docs/carte_donnees_v4.md`).
- **Annotation** : exacte par construction (le générateur connaît la position de chaque entité qu'il insère),
  `annotation_method: construction`, `verifie_humain: false` sur chaque passage.
- **Contrôle humain** : 36 passages (15 %, stratifiés par langue) annotés à l'aveugle par deux personnes.
  Kappa au token : 0,821 entre les deux humains ; 0,763 et 0,816 entre chaque humain et la construction.
- **Aucune donnée réelle** : tous les passages ont `source_type: simule_genere` ; le script de publication
  refuse tout autre passage. Les noms de personnes, sites et entreprises sont inventés et disjoints des
  autres jeux du projet (vérifié par `tests/test_gold_generateur.py`).

## Reproduire

```bash
python -m scripts.publier_ressource_v4      # reconstruit ce dossier depuis data/gold/synth_v4/
sha256sum -c ressource/caseforge_synth_v4/MANIFEST.sha256
```

## Limites

1. **Données synthétiques à gabarits** : 4 formats seulement ; la langue est plus régulière que dans de vrais
   documents. Un modèle entraîné uniquement ici généralise mal aux textes libres (voir les rapports du projet).
2. **Annotation par construction** : exacte par rapport au générateur, mais le contrôle humain ne couvre que
   15 % des passages ; les frontières de CONTRAINTE, PRODUIT / EQUIPEMENT et PROCESSUS restent les plus
   discutables.
3. **Arabe** : arabe standard uniquement, pas de tunisien ; 11 passages mixtes.
4. **Bruit** : une partie des documents simule un bruit de scan (champ `bruit`), sans vrai OCR.
5. **Usage** : recherche et enseignement. Ne pas utiliser seule pour garantir l'anonymat de documents réels.

## Citer

> Rjab B., Ben Jannet A., Alouini O., Mahmoud G. *CaseForge-Synth v4 : documents
> industriels synthétiques annotés en FR / AR / EN.* ESPRIM, 2026.
