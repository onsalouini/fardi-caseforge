"""LOT D (Gold) : contrôle de la PR « final_eval Gold » (generation/verifier_final_eval.py), sans lire le test."""

from __future__ import annotations

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "generation"))

import verifier_final_eval as V  # noqa: E402

RAPPORT = """| Composant | Lot |
|---|---|
| Fiche | D | gabarit v2 | **0,93** |
| Pipeline complet (E) | E | **0,76** (médiane 193 ms) |
| NER Gold XLM-R v4.1 s42 | C | **0,838** |
| NER Gold XLM-R v4 s42 | C | **0,803** |
| Anonymisation Gold s42 | B | fuite **0,9 %** |
"""


def test_controle_des_chiffres_pre_enregistres() -> None:
    etats = {nom: etat for nom, etat, _ in V.c4_chiffres(RAPPORT)}
    assert set(etats.values()) == {"OK"}
    faux = RAPPORT.replace("0,838", "0,812")
    assert dict((n, e) for n, e, _ in V.c4_chiffres(faux))["XLM-R v4.1 s42"] == "ÉCHEC"
    absent = "\n".join(ligne for ligne in RAPPORT.splitlines() if "Anonymisation Gold" not in ligne)
    assert dict((n, e) for n, e, _ in V.c4_chiffres(absent))["anonymisation Gold s42 (fuite)"] == "À VÉRIFIER"


def test_sections_1_a_7_comparees_sans_les_temps(monkeypatch, tmp_path: Path) -> None:
    ref = tmp_path / "ref.md"
    ref.write_text(RAPPORT.replace("193 ms", "313 ms"), encoding="utf-8")
    monkeypatch.setattr(V, "RACINE", tmp_path)
    monkeypatch.setattr(V, "REFERENCE", Path("ref.md"))
    assert V.c3_sections(RAPPORT)[0] == "OK"
    assert V.c3_sections(RAPPORT.replace("**0,93**", "**0,91**"))[0] == "ÉCHEC"


def test_perimetre_autorise() -> None:
    assert V.AUTORISES.match("scripts/final_eval.py") and V.AUTORISES.match("experiments.md")
    assert not V.AUTORISES.match("configs/anonymization.yaml")
    assert not V.AUTORISES.match("caseforge/models/xlmr_ner.py")
