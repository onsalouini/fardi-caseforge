"""LOT D (Gold) : ablation des textes libres sur XLM-R (generation/ablation_textes_libres.py), sans GPU ni modèle."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "generation"))

import ablation_textes_libres as A  # noqa: E402


def test_regle_de_decision_fixee_d_avance() -> None:
    assert A.decision(0, 0.555, 0.600).startswith("v4.1 retenu")
    assert A.decision(1, 0.555, 0.600).startswith("v4 gardé")  # perte démontrée sur une graine
    assert A.decision(0, 0.555, 0.555).startswith("v4 gardé")  # pas de gain sur lib_


def test_sorties_separees_du_v4() -> None:
    assert A.PREFIXE_V41 != "xlmr_v4" and "v41" in A.SYSTEMES["XLM-R v4.1 + bornes"]
    assert A.TRAIN_V41 != Path("data/gold/train_v4/train.jsonl")


def test_entrainement_refuse_sans_train_v41(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(A, "TRAIN_V41", tmp_path / "absent.jsonl")
    with pytest.raises(SystemExit, match="geler le train v4.1"):
        A.entrainer(13)


def test_option_garder_modele(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    import types

    train = tmp_path / "train.jsonl"
    train.write_text("", encoding="utf-8")
    monkeypatch.setattr(A, "TRAIN_V41", train)
    vus: list[list[str]] = []
    faux = types.SimpleNamespace(TRAIN_V4=None, prefixe=None, main=lambda: vus.append(list(sys.argv)))
    monkeypatch.setitem(sys.modules, "caseforge.models.xlmr_ner", faux)
    import caseforge

    paquet = types.SimpleNamespace(xlmr_ner=faux)
    monkeypatch.setitem(sys.modules, "caseforge.models", paquet)
    monkeypatch.setattr(caseforge, "models", paquet, raising=False)
    monkeypatch.setattr(sys, "argv", ["x"])
    A.entrainer(42, garder_modele=True)
    assert "--garder-modele" in vus[0] and faux.TRAIN_V4 == train
    assert faux.prefixe(types.SimpleNamespace(version="v4")) == "xlmr_v41"
    A.entrainer(42)
    assert "--garder-modele" not in vus[1]
