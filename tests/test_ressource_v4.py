"""Platinum, lot A : contrôles de la ressource publiée CaseForge-Synth v4."""
import hashlib
import json
from pathlib import Path

import pytest

DEST = Path(__file__).resolve().parents[1] / "ressource" / "caseforge_synth_v4"
pytestmark = pytest.mark.skipif(not DEST.exists(), reason="ressource non construite")


def _lire(nom):
    return [json.loads(l) for l in (DEST / "data" / nom).read_text(encoding="utf-8").splitlines() if l.strip()]


def test_manifeste():
    for ligne in (DEST / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
        h, chemin = ligne.split("  ", 1)
        assert hashlib.sha256((DEST / chemin).read_bytes()).hexdigest() == h, chemin


def test_synthetique_uniquement():
    assert all(p["source_type"] == "simule_genere" for p in _lire("passages.jsonl"))


def test_offsets_et_bio_alignes():
    passages = _lire("passages.jsonl")
    bio = _lire("passages.bio.jsonl")
    assert [p["passage_id"] for p in passages] == [b["passage_id"] for b in bio]
    for p in passages:
        for e in p["entities"]:
            assert p["text"][e["start"]:e["end"]] == e["text"]
    for b in bio:
        assert len(b["tokens"]) == len(b["ner_tags"])


def test_comptes():
    stats = json.loads((DEST / "stats.json").read_text(encoding="utf-8"))
    assert (stats["documents"], stats["passages"], stats["entites"]) == (30, 240, 678)
