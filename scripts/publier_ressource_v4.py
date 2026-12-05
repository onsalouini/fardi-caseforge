"""Platinum, lot A : assemble la ressource publiable « CaseForge-Synth v4 ».

Copie le jeu synthétique v4 (data/gold/synth_v4/) dans ressource/caseforge_synth_v4/,
ajoute les étiquettes BIO (JSONL et CoNLL, reprises du train v4 gelé), le guide
d'annotation v2 et un manifeste SHA-256. Ne lit ni data/final/ ni cfdata/ ni le test gelé.
Aucune donnée réelle : ne garde que les passages source_type = simule_genere.

Usage : python -m scripts.publier_ressource_v4
"""
from __future__ import annotations

import csv
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SRC = RACINE / "data" / "gold" / "synth_v4"
BIO_SRC = RACINE / "data" / "gold" / "train_v4" / "train.bio.jsonl"
GUIDE = RACINE / "docs" / "guide_annotation_v2.md"
DEST = RACINE / "ressource" / "caseforge_synth_v4"
LABELS = ["ORG", "PERSONNE", "SITE", "DONNEE_SENSIBLE", "PRODUIT",
          "EQUIPEMENT", "PROCESSUS", "INDICATEUR", "CONTRAINTE"]


def lire(chemin: Path) -> list[dict]:
    return [json.loads(l) for l in chemin.read_text(encoding="utf-8").splitlines() if l.strip()]


def ecrire(chemin: Path, lignes: list[dict]) -> None:
    chemin.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in lignes), encoding="utf-8")


def sha256(chemin: Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def main() -> dict:
    passages = lire(SRC / "passages.jsonl")
    reels = [p["passage_id"] for p in passages if p.get("source_type") != "simule_genere"]
    if reels:
        raise SystemExit(f"Passages non synthétiques, publication refusée : {reels[:5]}")
    ids = [p["passage_id"] for p in passages]
    bio = {b["passage_id"]: b for b in lire(BIO_SRC) if b["passage_id"] in set(ids)}
    manquants = [i for i in ids if i not in bio]
    if manquants:
        raise SystemExit(f"BIO manquant pour {len(manquants)} passages : {manquants[:5]}")

    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / "data").mkdir(parents=True)
    for nom in ["passages.jsonl", "documents.jsonl", "fiches.jsonl", "metadonnees.csv"]:
        shutil.copy2(SRC / nom, DEST / "data" / nom)
    bio_ord = [bio[i] for i in ids]
    ecrire(DEST / "data" / "passages.bio.jsonl", bio_ord)
    with open(DEST / "data" / "passages.conll", "w", encoding="utf-8") as f:
        for b in bio_ord:
            f.write(f"# passage_id = {b['passage_id']}\n")
            for tok, tag in zip(b["tokens"], b["ner_tags"]):
                f.write(f"{tok}\t{tag}\n")
            f.write("\n")
    shutil.copy2(GUIDE, DEST / "guide_annotation.md")

    stats = {
        "documents": len({p["doc_id"] for p in passages}),
        "passages": len(passages),
        "entites": sum(len(p["entities"]) for p in passages),
        "par_langue": dict(Counter(p["lang"] for p in passages)),
        "par_label": {l: sum(1 for p in passages for e in p["entities"] if e["label"] == l) for l in LABELS},
        "par_format": dict(Counter(p["format"] for p in passages)),
        "par_secteur": dict(Counter(p["secteur"] for p in passages)),
    }
    (DEST / "stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    fichiers = sorted(x for x in DEST.rglob("*") if x.is_file() and x.name not in {"MANIFEST.sha256", "README.md", "LICENSE.md"})
    (DEST / "MANIFEST.sha256").write_text(
        "".join(f"{sha256(x)}  {x.relative_to(DEST).as_posix()}\n" for x in fichiers), encoding="utf-8")
    return stats


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=2))
