"""Lot C · Platinum : tirage reproductible des fiches de l'étude d'utilité (sans lancer le pipeline)."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

CHEMIN = Path(__file__).resolve().parents[1] / "scripts" / "lot_c" / "select_fiches.py"
spec = importlib.util.spec_from_file_location("select_fiches", CHEMIN)
assert spec is not None and spec.loader is not None
sf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sf)

LANGUES = {f"syn_{lg}_{i:03d}": lg for lg in ("fr", "en", "ar") for i in range(6)}


def test_tirage_deterministe_et_quotas() -> None:
    a = sf.tirer(LANGUES, {"fr": 2, "en": 2, "ar": 1}, 2026)
    assert a == sf.tirer(LANGUES, {"fr": 2, "en": 2, "ar": 1}, 2026)
    assert len(a) == len(set(a)) == 5
    assert sorted(LANGUES[d] for d in a) == ["ar", "en", "en", "fr", "fr"]


def test_tirage_depend_de_la_graine() -> None:
    assert sf.tirer(LANGUES, {"fr": 2, "en": 2, "ar": 1}, 1) != sf.tirer(LANGUES, {"fr": 2, "en": 2, "ar": 1}, 2)


def test_quota_impossible() -> None:
    with pytest.raises(ValueError):
        sf.tirer(LANGUES, {"fr": 7}, 2026)


def test_seul_le_dev_est_lu(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        sf.documents_dev(tmp_path / "train.jsonl")


def test_fiche_markdown_sans_score() -> None:
    md = sf.fiche_markdown(
        1,
        "syn_fr_000",
        "fr",
        ["Texte du document."],
        {"titre": {"texte": "Cas"}, "objectifs": [{"texte": "Objectif 1"}], "contexte": None},
    )
    assert "# Fiche F1" in md and "> Texte du document." in md and "- Objectif 1" in md
    assert "*(vide)*" in md  # rubriques absentes affichées comme vides
    assert "score" not in md.lower()
