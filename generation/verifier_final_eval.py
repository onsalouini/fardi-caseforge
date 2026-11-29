"""LOT D (Gold) : contrôle de la PR « final_eval Gold » avant l'évaluation finale unique (étape 7 de l'équipe).

    python generation/verifier_final_eval.py --ref <branche ou commit de la PR>            # relance --essai-dev
    python generation/verifier_final_eval.py --ref <…> --rapport reports/final_eval_essai_dev.md  # rapport déjà fait

Contrôles, d'après le pré-enregistrement du 28/11 (`experiments.md`) ; aucun fichier du test gelé n'est lu ici :
  C1  garde-fou du test gelé (`tests/test_test_gele.py`) vert ;
  C2  depuis le tag `palier-gold`, la PR ne change que le script d'évaluation, son rapport d'essai, le journal et
      leurs tests : aucun réglage, seuil, modèle, données ni code de composant ;
  C3  les sections 1 à 7 du rapport d'essai sont identiques à l'essai de référence fait sur le tag ;
  C4  les sections Gold redonnent les chiffres de contrôle pré-enregistrés (XLM-R v4.1 s42 0,838, v4 s42 0,803,
      fuite de l'anonymisation Gold s42 0,9 %).
Chaque contrôle s'affiche OK, ÉCHEC ou À VÉRIFIER (une valeur que le script ne trouve pas dans le rapport).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
TAG = "palier-gold"
RAPPORT = Path("reports/final_eval_essai_dev.md")
REFERENCE = Path("reports/final_eval_essai_dev_palier_gold.md")  # essai fait sur le tag, sections 1 à 7
# Chemins que la PR peut toucher depuis le tag (tout le reste est un composant figé).
AUTORISES = re.compile(
    r"^(scripts/final_eval\.py|reports/final_eval_essai_dev\.md|experiments\.md|tests/test_final_eval\w*\.py)$"
)
CONTROLES = {  # valeurs du pré-enregistrement : (motif de la ligne, valeur attendue)
    "XLM-R v4.1 s42": (r"v4\.1", "0,838"),
    "XLM-R v4 s42": (r"v4(?!\.1)", "0,803"),
    "anonymisation Gold s42 (fuite)": (r"[Aa]nonymisation Gold", "0,9"),
}
COMPOSANTS_1_7 = ("Entités", "Anonymisation", "Type de passage", "Recherche", "Fiche", "Pipeline", "Cas similaires")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=RACINE, capture_output=True, text=True, check=True).stdout


def c1_garde_fou() -> tuple[str, str]:
    r = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "tests/test_test_gele.py"], cwd=RACINE, capture_output=True, text=True
    )
    derniere = (r.stdout.strip().splitlines() or [""])[-1]
    return ("OK" if r.returncode == 0 else "ÉCHEC"), derniere


COMPOSANTS = ("caseforge/", "configs/", "cfdata/", "data/")  # code et données figés au tag


def c2_fichiers(ref: str, base: str = "origin/main") -> tuple[str, str]:
    """Ce que la PR apporte (par rapport à `main`) reste dans le périmètre ; aucun composant n'a bougé depuis le tag."""
    pr = [f for f in git("diff", "--name-only", f"{base}...{ref}").split() if f]
    hors = [f for f in pr if not AUTORISES.match(f)]
    composants = [f for f in git("diff", "--name-only", TAG, ref).split() if f.startswith(COMPOSANTS)]
    if hors or composants:
        return "ÉCHEC", f"hors du périmètre de la PR : {hors} ; composants changés depuis le tag : {composants}"
    return "OK", f"la PR change {len(pr)} fichier(s), tous autorisés : {pr} ; aucun composant changé depuis le tag"


def lignes_composants(texte: str, noms: tuple[str, ...]) -> list[str]:
    return [ligne for ligne in texte.splitlines() if ligne.startswith("| ") and ligne[2:].startswith(noms)]


def c3_sections(rapport: str) -> tuple[str, str]:
    if not (RACINE / REFERENCE).exists():
        return "À VÉRIFIER", f"essai de référence absent : {REFERENCE} (le faire sur le tag)"
    ref = lignes_composants((RACINE / REFERENCE).read_text(encoding="utf-8"), COMPOSANTS_1_7)
    nouv = lignes_composants(rapport, COMPOSANTS_1_7)

    # la durée et les temps de réponse varient d'une exécution à l'autre : on les retire avant de comparer
    def sans_temps(lignes: list[str]) -> list[str]:
        return [re.sub(r"médiane \d+ ms", "médiane _ ms", ligne) for ligne in lignes]

    manquantes = [ligne for ligne in sans_temps(ref) if ligne not in sans_temps(nouv)]
    if manquantes:
        return "ÉCHEC", f"{len(manquantes)} ligne(s) des sections 1 à 7 ont changé, ex. : {manquantes[0][:120]}"
    return "OK", f"{len(ref)} ligne(s) des sections 1 à 7 identiques à l'essai sur le tag"


def c4_chiffres(rapport: str) -> list[tuple[str, str, str]]:
    sorties = []
    for nom, (motif, attendu) in CONTROLES.items():
        # la ligne du composant, ou la ligne « micro » d'un tableau détaillé dont l'en-tête nomme le modèle
        lignes = [ligne for ligne in rapport.splitlines() if ligne.startswith("|") and re.search(motif, ligne)]
        if nom.startswith("XLM-R"):
            lignes += [ligne for ligne in rapport.splitlines() if ligne.startswith("| micro |")]
        if not lignes:
            sorties.append((nom, "À VÉRIFIER", f"aucune ligne du rapport ne correspond ; attendu {attendu}"))
        elif any(attendu in ligne for ligne in lignes):
            sorties.append((nom, "OK", f"{attendu} retrouvé"))
        else:
            sorties.append((nom, "ÉCHEC", f"attendu {attendu} ; lignes : {lignes[0][:120]}"))
    return sorties


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]  # console Windows (cp1252)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ref", required=True, help="branche ou commit de la PR « final_eval Gold »")
    ap.add_argument("--rapport", type=Path, help="rapport d'essai déjà produit (sinon --essai-dev est relancé)")
    args = ap.parse_args()
    if args.rapport is None:
        subprocess.run([sys.executable, "-m", "scripts.final_eval", "--essai-dev"], cwd=RACINE, check=True)
        args.rapport = RAPPORT
    rapport = (RACINE / args.rapport).read_text(encoding="utf-8")
    resultats = [("C1 garde-fou du test gelé", *c1_garde_fou()), ("C2 périmètre de la PR", *c2_fichiers(args.ref))]
    resultats.append(("C3 sections 1 à 7 inchangées", *c3_sections(rapport)))
    resultats += [(f"C4 {nom}", etat, detail) for nom, etat, detail in c4_chiffres(rapport)]
    for nom, etat, detail in resultats:
        print(f"{etat:11} {nom} : {detail}")
    echecs = sum(etat == "ÉCHEC" for _, etat, _ in resultats)
    print(f"\n{echecs} échec(s) ; « À VÉRIFIER » = à regarder à l'œil dans le rapport.")
    return 1 if echecs else 0


if __name__ == "__main__":
    raise SystemExit(main())
