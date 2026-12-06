"""Lot C · Platinum : sélection reproductible des fiches montrées aux enseignants (étude d'utilité).

    python scripts/lot_c/select_fiches.py                 # graine 2026, écrit docs/lot_c_etude_utilite/fiches/

Protocole : `docs/lot_c_etude_utilite/protocole.md`, section 3. Aucun choix à la main :
  - documents tirés dans le **dev** seulement (`data/final/dev.jsonl`, lu sans modification), par langue du document
    (`doc_lang`) : 2 fr, 2 en, 1 ar, tirage aléatoire simple avec une graine fixe, puis ordre de présentation mélangé
    avec la même graine ;
  - fiche produite par le pipeline CaseForge au palier Gold, sans aucun réglage : type de passage e5 (Lot C),
    anonymisation `union_fichier` du gel Gold (Lot B, identifiants des passages du dev), fiche par gabarit v2 (Lot D),
    contrôle des ajouts et omissions (Lot D) ;
  - contrôle de fuite : une entité sensible du gold (`SENSITIVE_LABELS`) visible dans la fiche ou dans le texte source
    anonymisé est consignée dans `selection.json` (la fiche est montrée telle quelle).

Sorties : `F1.md` à `F5.md` (texte source anonymisé puis fiche) et `selection.json` (graine, empreinte du fichier
source, commit, options du pipeline, documents tirés, fuites, contrôle). Le test gelé n'est jamais lu.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE))

DEV = RACINE / "data" / "final" / "dev.jsonl"
SORTIE = RACINE / "docs" / "lot_c_etude_utilite" / "fiches"
GRAINE = 2026
QUOTAS: dict[str, int] = {"fr": 2, "en": 2, "ar": 1}  # langue du document -> nombre de fiches
OPTIONS_PIPELINE: dict[str, Any] = {"backend": "union_fichier", "ptype": "e5", "controle": True}
RUBRIQUES: list[tuple[str, str]] = [  # clé de la fiche (contrat du pipeline) -> titre affiché
    ("titre", "Titre"),
    ("contexte", "Contexte"),
    ("objectifs", "Objectifs"),
    ("donnees", "Données disponibles"),
    ("contraintes", "Contraintes"),
    ("consignes", "Consignes"),
    ("livrables", "Livrables"),
    ("criteres_evaluation", "Critères d'évaluation"),
]
NOMS_LANGUE = {"fr": "français", "en": "anglais", "ar": "arabe"}


def documents_dev(chemin: Path = DEV) -> dict[str, list[dict[str, Any]]]:
    """Passages du dev groupés par document, dans l'ordre des identifiants (comme `scripts/e_bout_en_bout_gold.py`)."""
    if chemin.name != "dev.jsonl":
        raise ValueError(f"seul le dev est autorisé pour l'étude d'utilité, pas {chemin.name}")
    par_doc: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if ligne.strip():
            p = json.loads(ligne)
            par_doc[p["doc_id"]].append(p)
    return {d: sorted(ps, key=lambda p: p["passage_id"]) for d, ps in sorted(par_doc.items())}


def tirer(langues: dict[str, str], quotas: dict[str, int], graine: int) -> list[str]:
    """Tire `quotas[l]` documents par langue avec `random.Random(graine)`, puis mélange l'ordre de présentation.

    `langues` associe chaque `doc_id` à sa langue. Déterministe : mêmes entrées, même graine, même liste.
    """
    rng = random.Random(graine)
    tires: list[str] = []
    for lang, n in quotas.items():
        candidats = sorted(d for d, lg in langues.items() if lg == lang)
        if len(candidats) < n:
            raise ValueError(f"{lang} : {len(candidats)} documents au dev pour {n} demandés")
        tires += rng.sample(candidats, n)
    rng.shuffle(tires)
    return tires


def _textes(valeur: Any) -> list[str]:
    """Textes d'une rubrique de fiche (dictionnaire, liste de dictionnaires, ou vide)."""
    if not valeur:
        return []
    elements = valeur if isinstance(valeur, list) else [valeur]
    return [e["texte"] for e in elements if isinstance(e, dict) and e.get("texte")]


def fiche_markdown(numero: int, doc_id: str, lang: str, source: list[str], fiche: dict[str, Any]) -> str:
    """Fichier montré à l'enseignant : texte source anonymisé, puis fiche, sans score ni information sur le système."""
    lignes = [
        f"# Fiche F{numero}",
        "",
        f"Document `{doc_id}` · langue : {NOMS_LANGUE.get(lang, lang)}. Les noms de personnes, d'entreprises, de sites",
        "et les données sensibles sont remplacés par des étiquettes entre crochets (par exemple `[ENTREPRISE_A]`).",
        "",
        "## 1. Document source (anonymisé)",
        "",
    ]
    for t in source:
        lignes += [f"> {t}", ""]
    lignes += ["## 2. Fiche produite par CaseForge", ""]
    for cle, titre in RUBRIQUES:
        textes = _textes(fiche.get(cle))
        lignes.append(f"### {titre}")
        lignes.append("")
        if not textes:
            lignes.append("*(vide)*")
        elif cle in ("titre", "contexte"):
            lignes += textes
        else:
            lignes += [f"- {t}" for t in textes]
        lignes.append("")
    return "\n".join(lignes)


def fuites(passages: list[dict[str, Any]], texte: str) -> list[str]:
    """Entités sensibles du gold dont la surface se retrouve dans `texte` (méthode de `e_bout_en_bout_gold.py`)."""
    from caseforge.eval.leak import motif_surface, normaliser
    from caseforge.labels import SENSITIVE_LABELS

    cible = normaliser(texte)
    return [
        f"{e['label']} « {p['text'][e['start'] : e['end']]} »"
        for p in passages
        for e in p["entities"]
        if e["label"] in SENSITIVE_LABELS
        and (m := motif_surface(p["text"], e["start"], e["end"])) is not None
        and m.search(cible)
    ]


def produire(doc_id: str, passages: list[dict[str, Any]]) -> dict[str, Any]:
    """Sortie du pipeline Gold pour un document du dev (texte brut = passages joints par une ligne vide)."""
    from caseforge.pipeline import traiter

    s = traiter(
        "\n\n".join(p["text"] for p in passages),
        langue=passages[0]["doc_lang"],
        doc_id=doc_id,
        passage_ids=[p["passage_id"] for p in passages],
        **OPTIONS_PIPELINE,
    )
    if [x["text"] for x in s["passages"]] != [p["text"] for p in passages]:
        raise RuntimeError(f"{doc_id} : le découpage du pipeline ne retrouve pas les passages du dev")
    return s


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--graine", type=int, default=GRAINE)
    ap.add_argument("--sortie", type=Path, default=SORTIE)
    a = ap.parse_args(argv)

    docs = documents_dev()
    langues = {d: ps[0]["doc_lang"] for d, ps in docs.items()}
    tires = tirer(langues, QUOTAS, a.graine)
    a.sortie.mkdir(parents=True, exist_ok=True)
    selection: list[dict[str, Any]] = []
    for k, doc_id in enumerate(tires, start=1):
        s = produire(doc_id, docs[doc_id])
        source = [p["texte"] for p in s["anonymise"]["passages"] if p["texte"].strip()]
        (a.sortie / f"F{k}.md").write_text(
            fiche_markdown(k, doc_id, langues[doc_id], source, s["fiche"]) + "\n", encoding="utf-8"
        )
        selection.append(
            {
                "fiche": f"F{k}",
                "doc_id": doc_id,
                "langue": langues[doc_id],
                "source": doc_id.split("_")[0],
                "n_passages": len(docs[doc_id]),
                "fuites_fiche": fuites(docs[doc_id], json.dumps(s["fiche"], ensure_ascii=False)),
                "fuites_source_anonymisee": fuites(docs[doc_id], "\n".join(source)),
                "fuites_detectees_par_le_pipeline": s["metriques"]["fuites_detectees"],
                "controle_ajouts": len(s["controle"]["ajouts"]),
                "controle_omissions": len(s["controle"]["omissions"]),
            }
        )
        print(f"F{k} {doc_id} ({langues[doc_id]}) : fuites fiche {len(selection[-1]['fuites_fiche'])}")

    commit = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=RACINE, capture_output=True, text=True, check=False
    ).stdout.strip()
    meta = {
        "graine": a.graine,
        "quotas": QUOTAS,
        "fichier_source": DEV.relative_to(RACINE).as_posix(),
        "sha256_source": hashlib.sha256(DEV.read_bytes().replace(b"\r\n", b"\n")).hexdigest(),
        "commit": commit,
        "pipeline": {"fonction": "caseforge.pipeline.traiter", "passage_ids": "ceux du dev", **OPTIONS_PIPELINE},
        "fiches": selection,
    }
    (a.sortie / "selection.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"-> {a.sortie.relative_to(RACINE).as_posix()}/F1.md … F{len(tires)}.md, selection.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
