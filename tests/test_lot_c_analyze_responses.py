"""Lot C · Platinum : analyse des réponses de l'étude d'utilité, testée UNIQUEMENT sur la fixture TEST_ONLY.

`tests/fixtures/fake_responses_TEST_ONLY.csv` contient des réponses fictives (aucun enseignant réel) : 5 lignes, dont
un refus de consentement, un identifiant en double (E2, la dernière réponse compte) et un évaluateur (E3) qui ne lit
pas la langue de F1.
"""

from __future__ import annotations

import importlib.util
import itertools
import random
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
FIXTURE = RACINE / "tests" / "fixtures" / "fake_responses_TEST_ONLY.csv"
spec = importlib.util.spec_from_file_location(
    "analyze_responses", RACINE / "scripts" / "lot_c" / "analyze_responses.py"
)
assert spec is not None and spec.loader is not None
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)


def _lancer(tmp_path: Path, *extra: str) -> int:
    return ar.main([str(FIXTURE), "--sortie", str(tmp_path / "out"), "--commentaires", str(tmp_path / "c.md"), *extra])


def test_fixture_refusee_sans_option(tmp_path: Path) -> None:
    assert _lancer(tmp_path) == 2
    assert not (tmp_path / "out").exists()


def test_fixture_jamais_ecrite_dans_le_dossier_de_l_etude(tmp_path: Path) -> None:
    code = ar.main([str(FIXTURE), "--fixture-test", "--sortie", str(ar.DOSSIER_ETUDE / "resultats")])
    assert code == 2
    assert not (ar.DOSSIER_ETUDE / "resultats" / "resultats.md").exists()


def test_analyse_de_la_fixture(tmp_path: Path) -> None:
    assert _lancer(tmp_path, "--fixture-test") == 0
    md = (tmp_path / "out" / "resultats.md").read_text(encoding="utf-8")
    assert md.startswith("> **DONNÉES FICTIVES — TEST UNIQUEMENT")
    assert "5 réponse(s) reçue(s), 1 sans consentement" in md
    assert "1 doublon(s) d'identifiant remplacé(s), **3 évaluateur(s) analysé(s)**" in md
    assert (tmp_path / "out" / "resultats.png").stat().st_size > 0
    assert "FICTIF" in (tmp_path / "c.md").read_text(encoding="utf-8")  # commentaires hors du rapport


def test_consentement_doublon_et_langue() -> None:
    reponses, eff = ar.filtrer(ar.lire_csv(FIXTURE))
    assert eff == {"recues": 5, "sans_consentement": 1, "doublons_remplaces": 1, "analysees": 3}
    assert sorted(r["Identifiant anonyme"] for r in reponses) == ["E1", "E2", "E3"]
    obs = ar.notes(reponses, ["F1", "F2", "F3", "F4", "F5"])
    f1 = [o for o in obs if o["fiche"] == "F1"]
    assert sorted(o["evaluateur"] for o in f1) == ["E1", "E2"]  # E3 ne lit pas la langue de F1
    assert [o["utilite"] for o in f1] == [4.0, 4.0]  # E2 : la seconde réponse remplace la première
    e1_f5 = next(o for o in obs if o["evaluateur"] == "E1" and o["fiche"] == "F5")
    assert e1_f5["temps"] == 6.5 and e1_f5["erreur_autre"]  # virgule décimale ; case « Autre »


def test_refus_sans_reponse_consentie(tmp_path: Path) -> None:
    lignes = FIXTURE.read_text(encoding="utf-8").splitlines()
    refus = tmp_path / "refus_seul_TEST_ONLY.csv"
    refus.write_text("\n".join([lignes[0], *[x for x in lignes[1:] if ",Je refuse," in x]]) + "\n", encoding="utf-8")
    with pytest.raises(ar.AnalyseImpossible, match="aucune réponse réelle"):
        ar.analyser(ar.lire_csv(refus), "refus")
    code = ar.main(
        [str(refus), "--fixture-test", "--sortie", str(tmp_path / "o"), "--commentaires", str(tmp_path / "c")]
    )
    assert code == 2


def test_resume_sans_invention() -> None:
    assert ar.resume([]) == {"n": 0, "moyenne": None, "ecart_type": None, "mediane": None, "min": None, "max": None}
    s = ar.resume([2.0, 4.0, 3.0])
    assert s["n"] == 3 and s["moyenne"] == 3.0 and s["mediane"] == 3.0 and s["ecart_type"] == pytest.approx(1.0)


def _alpha_par_paires(unites: dict[str, dict[str, float]]) -> float:
    """Alpha ordinal calculé autrement : moyenne des écarts entre paires dans une unité / entre toutes les paires."""
    valeurs = [list(v.values()) for v in unites.values() if len(v) >= 2]
    tout = [x for vals in valeurs for x in vals]
    cats = sorted(set(tout))
    n_c = {c: tout.count(c) for c in cats}

    def delta(c: float, k: float) -> float:
        lo, hi = sorted((cats.index(c), cats.index(k)))
        return (sum(n_c[cats[g]] for g in range(lo, hi + 1)) - (n_c[c] + n_c[k]) / 2) ** 2

    d_o = sum(delta(a, b) / (len(vals) - 1) for vals in valeurs for a, b in itertools.permutations(vals, 2)) / len(tout)
    d_e = sum(delta(a, b) for a, b in itertools.permutations(tout, 2)) / (len(tout) * (len(tout) - 1))
    return 1 - d_o / d_e


def test_alpha_accord_parfait_et_formule_independante() -> None:
    parfait = {"F1": {"E1": 2, "E2": 2, "E3": 2}, "F2": {"E1": 5, "E2": 5}, "F3": {"E1": 3, "E3": 3}}
    assert ar.alpha_krippendorff_ordinal(parfait) == pytest.approx(1.0)
    rng = random.Random(0)
    for _ in range(20):
        unites = {
            f"F{k}": {f"E{e}": float(rng.randint(1, 5)) for e in range(1, 5) if rng.random() < 0.8} for k in range(1, 6)
        }
        attendu = ar.alpha_krippendorff_ordinal(unites)
        if attendu is not None:
            assert attendu == pytest.approx(_alpha_par_paires(unites))


def test_alpha_non_defini() -> None:
    assert ar.alpha_krippendorff_ordinal({"F1": {"E1": 3}}) is None  # aucune paire
    assert ar.alpha_krippendorff_ordinal({"F1": {"E1": 3, "E2": 3}}) is None  # aucune variation
