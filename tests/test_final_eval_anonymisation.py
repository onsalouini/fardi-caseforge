"""Section 2 bis de l'évaluation finale (anonymisation Gold, Lot B) : refus d'un fichier de prédictions incomplet."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.final_eval import anonymisation_gold


def test_refuse_fichier_incomplet(tmp_path: Path) -> None:
    """Un passage du fichier NER du split sans prédiction XLM-R est refusé, sans retour silencieux aux règles."""
    fichier = tmp_path / "xlmr_v4.jsonl"
    fichier.write_text(json.dumps({"passage_id": "p1", "entities": []}) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="sans prédiction"):
        anonymisation_gold([], [], fichier, {"p1", "p2"})


def test_accepte_fichier_complet_sans_document(tmp_path: Path) -> None:
    """Fichier complet : la section mesure (ici sur zéro document) sans lever d'erreur."""
    fichier = tmp_path / "xlmr_v4.jsonl"
    fichier.write_text(json.dumps({"passage_id": "p1", "entities": []}) + "\n", encoding="utf-8")
    res = anonymisation_gold([], [], fichier, {"p1"})
    assert res["fuite"]["global"]["n"] == 0
    assert res["sans_prediction"] == 0
