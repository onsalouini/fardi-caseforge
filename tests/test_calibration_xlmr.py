"""Lot D · Platinum : calibration de XLM-R (calculs purs et analyse de bout en bout sur des logits factices)."""

from __future__ import annotations

import gzip
import json
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "generation"))

import calibration_xlmr as cx  # noqa: E402

from caseforge.labels import LABELS  # noqa: E402


def test_tags_suivent_les_etiquettes_officielles():
    assert len(cx.TAGS) == 1 + 2 * len(LABELS)
    assert cx.TAGS[0] == "O" and set(t[2:] for t in cx.TAGS[1:]) == set(LABELS)


def test_softmax_et_temperature():
    p = cx.softmax([2.0, 0.0, 0.0])
    assert abs(sum(p) - 1) < 1e-9 and p[0] > p[1]
    assert max(cx.softmax([2.0, 0.0, 0.0], 3.0)) < max(p)  # T > 1 adoucit
    assert max(cx.softmax([2.0, 0.0, 0.0], 0.5)) > max(p)  # T < 1 durcit


def test_ece_parfaite_et_surconfiance():
    assert cx.ece([0.8] * 10, [True] * 8 + [False] * 2) == pytest.approx(0.0)
    assert cx.ece([0.95] * 10, [True] * 5 + [False] * 5) == pytest.approx(0.45)
    assert math.isnan(cx.ece([], []))


def test_fiabilite_et_brier():
    pts = cx.fiabilite([0.1, 0.12, 0.9], [False, True, True])
    assert [p["n"] for p in pts] == [2, 1] and pts[0]["exactitude"] == 0.5
    assert cx.brier([1.0, 0.0], [True, False]) == 0.0


def test_auroc():
    assert cx.auroc([0.9, 0.8, 0.2, 0.1], [True, True, False, False]) == pytest.approx(1.0)
    assert cx.auroc([0.1, 0.2, 0.8, 0.9], [True, True, False, False]) == pytest.approx(0.0)
    assert cx.auroc([0.5, 0.5], [True, False]) == pytest.approx(0.5)
    assert math.isnan(cx.auroc([0.5], [True]))


def test_temperature_corrige_la_surconfiance():
    # logits trop sûrs : 60 % justes avec une marge de 6 -> la température optimale est > 1
    sous_mots = [([6.0, 0.0, 0.0], 0)] * 60 + [([6.0, 0.0, 0.0], 1)] * 40
    t = cx.ajuster_temperature(sous_mots)
    assert t > 1.5
    assert cx.nll(sous_mots, t) < cx.nll(sous_mots, 1.0)


def test_plis_disjoints_et_deterministes():
    a, b = cx.plis_par_document(["d1", "d2", "d3", "d4", "d1"])
    assert a.isdisjoint(b) and a | b == {"d1", "d2", "d3", "d4"}
    assert (a, b) == cx.plis_par_document(["d4", "d3", "d2", "d1"])


def test_masquer_ignore_les_etiquettes_non_annotees():
    lg = [0.0] * len(cx.TAGS)
    lg[cx.T2I["B-PRODUIT"]] = 9.0
    m = cx.masquer(lg, {"ORG", "PERSONNE", "SITE"})
    assert m[cx.T2I["B-PRODUIT"]] == -1e4 and m[cx.T2I["B-ORG"]] == 0.0


def test_couvertes():
    assert cx.couvertes({}) == set(LABELS)
    assert cx.couvertes({"labels_couverts": "ORG,SITE"}) == {"ORG", "SITE"}


# ------------------------------------------------------------- bout en bout sur un mini-jeu factice (sans GPU)
TEXTE = "La société Alpha Plast à Sfax"
GOLD = [
    {
        "doc_id": f"syn_fr_{i:03d}",
        "passage_id": f"syn_fr_{i:03d}_p000",
        "text": TEXTE,
        "doc_lang": "fr",
        "lang": "fr",
        "entities": [{"start": 11, "end": 22, "label": "ORG"}, {"start": 25, "end": 29, "label": "SITE"}],
    }
    for i in range(4)
]


def _logits(row: dict, juste: bool) -> dict:
    """Sous-mots = mots ; logits qui prédisent le gold (ou ratent SITE), avec une marge de 4."""
    offs, pos = [], 0
    for mot in row["text"].split(" "):
        offs.append([pos, pos + len(mot)])
        pos += len(mot) + 1
    tags = ["O", "O", "B-ORG", "I-ORG", "O", "B-SITE" if juste else "O"]
    lg = []
    for t in tags:
        v = [0.0] * len(cx.TAGS)
        v[cx.T2I[t]] = 4.0
        lg.append(v)
    return {"passage_id": row["passage_id"], "offsets": offs, "logits": lg}


@pytest.fixture
def mini(tmp_path, monkeypatch):
    monkeypatch.setattr(cx, "DOSSIER", tmp_path / "logits")
    monkeypatch.setattr(cx, "RAPPORT", tmp_path / "rapport.md")
    monkeypatch.setattr(cx, "FIGURE", Path("reports") / "figures" / "test_fiabilite.png")
    monkeypatch.setattr(cx, "GRAINES", (13, 42))
    monkeypatch.setattr(cx, "charger_jeu", lambda jeu: GOLD)
    monkeypatch.setattr(cx, "figure", lambda pg: None)
    cx.DOSSIER.mkdir()
    for jeu in cx.JEUX:
        for g in cx.GRAINES:
            with gzip.open(cx.fichier_logits(jeu, g), "wt", encoding="utf-8") as f:
                for k, r in enumerate(GOLD):
                    f.write(json.dumps(_logits(r, juste=k % 2 == 0)) + "\n")
    return tmp_path


def test_analyse_graine_f1_et_confiance(mini):
    a = cx.analyser_graine("dev", 13, GOLD)
    f1 = cx.f1_token(a["evaluation"])
    assert f1["par_etiquette"]["ORG"] == pytest.approx(1.0)
    assert f1["micro"] == pytest.approx(2 * 6 / (2 * 6 + 0 + 2))  # 6 vrais positifs, 2 SITE manqués
    assert all(e["juste"] for e in a["entites"]) and len(a["entites"]) == 6
    assert all(0.5 < e["confiance"] < 1 for e in a["entites"])


def test_temperature_ne_change_pas_la_f1(mini):
    a = cx.analyser_graine("dev", 13, GOLD, 1.0)
    b = cx.analyser_graine("dev", 13, GOLD, 3.0)
    assert cx.f1_token(a["evaluation"])["micro"] == cx.f1_token(b["evaluation"])["micro"]
    assert mean_conf(b) < mean_conf(a)


def mean_conf(a: dict) -> float:
    return sum(e["confiance"] for e in a["entites"]) / len(a["entites"])


def test_analyser_ecrit_le_rapport(mini):
    texte = cx.analyser()
    assert "## 1. Généralisation" in texte and "## 2. Calibration" in texte
    assert cx.RAPPORT.read_text(encoding="utf-8") == texte
    for lab in LABELS:
        assert f"| {lab} |" in texte


def test_analyser_refuse_sans_logits(tmp_path, monkeypatch):
    monkeypatch.setattr(cx, "DOSSIER", tmp_path / "vide")
    with pytest.raises(SystemExit, match="Logits manquants"):
        cx.analyser()
