"""Lot C · Platinum : analyse des réponses réelles des enseignants à l'étude d'utilité.

    python scripts/lot_c/analyze_responses.py data/lot_c/reponses_brutes.csv
    python scripts/lot_c/analyze_responses.py <csv> --sortie <dossier>    # défaut : …/lot_c_etude_utilite/resultats

Entrée : l'export CSV du Google Form (`docs/lot_c_etude_utilite/questionnaire.md`), gardé hors Git (`data/lot_c/`).
Analyse fixée avant la collecte (`protocole.md`, section 7) :
  1. lignes sans « J'accepte de participer » exclues ; fiches marquées « Je ne lis pas cette langue » exclues pour
     la fiche concernée ; effectifs rapportés à chaque étape ;
  2. utilité, exactitude (Likert 1 à 5) et temps de correction (minutes), globalement et par fiche : n, moyenne ±
     écart-type, médiane, min-max ;
  3. nombre de fiches où chaque type d'erreur est coché ;
  4. alpha de Krippendorff ordinal (utilité, exactitude) seulement si au moins 3 évaluateurs ;
  5. graphique des notes par fiche (`resultats.png`) ;
  6. commentaires libres écrits dans `data/lot_c/commentaires_a_relire.md` (hors Git) pour la synthèse qualitative
     manuelle ; le rapport versionné n'en donne que le nombre.

Garde-fous : refus (code 2, message clair) s'il n'y a aucune réponse consentie ; refus d'un fichier « TEST_ONLY »
sans `--fixture-test`, et dans ce cas aucune écriture dans `docs/` (sortie obligatoire hors du dossier de l'étude).
Aucune valeur n'est inventée ni imputée : une case vide reste absente.
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Any

RACINE = Path(__file__).resolve().parents[2]
SORTIE = RACINE / "docs" / "lot_c_etude_utilite" / "resultats"
COMMENTAIRES = RACINE / "data" / "lot_c" / "commentaires_a_relire.md"
DOSSIER_ETUDE = RACINE / "docs" / "lot_c_etude_utilite"

COL_CONSENTEMENT = "Consentement"
ACCORD = "J'accepte de participer"
COL_ID = "Identifiant anonyme"
NE_LIT_PAS = "Je ne lis pas cette langue"
ERREURS = (
    "Information inventée",
    "Information fausse",
    "Information importante oubliée",
    "Mauvaise rubrique",
    "Langue ou formulation incorrecte",
    "Donnée sensible visible",
    "Aucune erreur",
)
CRITERES = {"Utilité": "utilite", "Exactitude": "exactitude", "Temps de correction (minutes)": "temps"}
SEP = " · "
MIN_EVALUATEURS_ACCORD = 3


class AnalyseImpossible(Exception):
    """Données insuffisantes ou interdites : l'analyse ne doit pas tourner."""


# ---------------------------------------------------------------- lecture


def lire_csv(chemin: Path) -> list[dict[str, str]]:
    """Lignes de l'export Google Forms (UTF-8, avec ou sans BOM), en-têtes et valeurs nettoyés des blancs."""
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        return [{(k or "").strip(): (v or "").strip() for k, v in ligne.items()} for ligne in csv.DictReader(f)]


def fiches_du_formulaire(colonnes: list[str]) -> list[str]:
    """Identifiants des fiches (F1, F2…) trouvés dans les en-têtes « Fk · Utilité »."""
    trouves = {m.group(1) for c in colonnes if (m := re.fullmatch(r"(F\d+) · Utilité", c))}
    return sorted(trouves, key=lambda f: int(f[1:]))


def nombre(valeur: str) -> float | None:
    """Nombre d'une cellule (virgule décimale acceptée), None si vide ou illisible."""
    v = valeur.replace(",", ".").strip()
    if not v:
        return None
    try:
        x = float(v)
    except ValueError:
        return None
    return x if math.isfinite(x) else None


def filtrer(lignes: list[dict[str, str]]) -> tuple[list[dict[str, str]], dict[str, int]]:
    """Garde les réponses consenties ; pour un même identifiant, garde la dernière. Renvoie aussi les effectifs."""
    consenties = [ligne for ligne in lignes if ligne.get(COL_CONSENTEMENT, "") == ACCORD]
    par_id: dict[str, dict[str, str]] = {}
    for ligne in consenties:  # l'export est dans l'ordre d'arrivée : la dernière réponse remplace la précédente
        par_id[ligne.get(COL_ID, "") or f"sans_identifiant_{len(par_id) + 1}"] = ligne
    effectifs = {
        "recues": len(lignes),
        "sans_consentement": len(lignes) - len(consenties),
        "doublons_remplaces": len(consenties) - len(par_id),
        "analysees": len(par_id),
    }
    return list(par_id.values()), effectifs


def notes(reponses: list[dict[str, str]], fiches: list[str]) -> list[dict[str, Any]]:
    """Une ligne par (évaluateur, fiche) lue : utilité, exactitude, temps, erreurs cochées, commentaire."""
    sortie = []
    for r in reponses:
        for f in fiches:
            if r.get(f"{f}{SEP}Langue", "") == NE_LIT_PAS:
                continue
            ligne: dict[str, Any] = {"evaluateur": r.get(COL_ID, ""), "fiche": f}
            for titre, cle in CRITERES.items():
                ligne[cle] = nombre(r.get(f"{f}{SEP}{titre}", ""))
            cochees = r.get(f"{f}{SEP}Erreurs relevées", "")
            ligne["erreurs"] = [e for e in ERREURS if e in cochees]
            ligne["erreur_autre"] = _autre(cochees)
            ligne["commentaire"] = r.get(f"{f}{SEP}Commentaire", "")
            if any(ligne[c] is not None for c in CRITERES.values()) or ligne["erreurs"] or ligne["commentaire"]:
                sortie.append(ligne)
    return sortie


def _autre(cochees: str) -> bool:
    """Vrai si la case « Autre » contient un texte en plus des choix prévus."""
    reste = cochees
    for e in ERREURS:
        reste = reste.replace(e, "")
    return bool(reste.replace(",", "").strip())


# ---------------------------------------------------------------- statistiques


def resume(valeurs: list[float]) -> dict[str, float | int | None]:
    """n, moyenne, écart-type (n − 1), médiane, min, max ; None quand la statistique n'est pas définie."""
    n = len(valeurs)
    return {
        "n": n,
        "moyenne": statistics.fmean(valeurs) if n else None,
        "ecart_type": statistics.stdev(valeurs) if n >= 2 else None,
        "mediane": statistics.median(valeurs) if n else None,
        "min": min(valeurs) if n else None,
        "max": max(valeurs) if n else None,
    }


def alpha_krippendorff_ordinal(unites: dict[str, dict[str, float]]) -> float | None:
    """Alpha de Krippendorff, métrique ordinale. `unites` : fiche -> {évaluateur: note}. Valeurs manquantes admises.

    Matrice de coïncidences (Krippendorff 2011) ; les unités notées par moins de 2 évaluateurs sont ignorées.
    Renvoie None si moins de 2 valeurs appariables ou si aucune variation (désaccord attendu nul).
    """
    paires = [list(v.values()) for v in unites.values() if len(v) >= 2]
    categories = sorted({x for vals in paires for x in vals})
    if not paires or len(categories) < 2:
        return None
    o: dict[tuple[float, float], float] = Counter()
    for vals in paires:
        m = len(vals)
        for i, a in enumerate(vals):
            for j, b in enumerate(vals):
                if i != j:
                    o[(a, b)] += 1 / (m - 1)
    n_c = {c: sum(o[(c, k)] for k in categories) for c in categories}
    n = sum(n_c.values())

    def delta(c: float, k: float) -> float:
        lo, hi = sorted((categories.index(c), categories.index(k)))
        cumul = sum(n_c[categories[g]] for g in range(lo, hi + 1))
        return (cumul - (n_c[c] + n_c[k]) / 2) ** 2

    d_o = sum(o[(c, k)] * delta(c, k) for c in categories for k in categories)
    d_e = sum(n_c[c] * n_c[k] * delta(c, k) for c in categories for k in categories) / (n - 1)
    return None if d_e == 0 else 1 - d_o / d_e


# ---------------------------------------------------------------- rapport


def _fmt(x: float | int | None, d: int = 2) -> str:
    return "—" if x is None else (str(x) if isinstance(x, int) else f"{x:.{d}f}".replace(".", ","))


def _ligne_resume(nom: str, s: dict[str, Any]) -> str:
    moy = "—" if s["moyenne"] is None else f"{_fmt(s['moyenne'])} ± {_fmt(s['ecart_type'])}"
    etendue = "—" if s["min"] is None else f"{s['min']:g}-{s['max']:g}".replace(".", ",")
    return f"| {nom} | {s['n']} | {moy} | {_fmt(s['mediane'])} | {etendue} |"


def analyser(lignes: list[dict[str, str]], source: str, test_only: bool = False) -> tuple[list[str], dict[str, Any]]:
    """Lignes Markdown du rapport et données du graphique. `AnalyseImpossible` sans réponse consentie."""
    colonnes = list(lignes[0]) if lignes else []
    if COL_CONSENTEMENT not in colonnes:
        raise AnalyseImpossible(f"colonne « {COL_CONSENTEMENT} » absente : ce n'est pas l'export du formulaire")
    fiches = fiches_du_formulaire(colonnes)
    if not fiches:
        raise AnalyseImpossible("aucune colonne « Fk · Utilité » : ce n'est pas l'export du formulaire")
    reponses, eff = filtrer(lignes)
    if eff["analysees"] < 1:
        raise AnalyseImpossible(
            f"aucune réponse réelle avec consentement ({eff['recues']} ligne(s) reçue(s), "
            f"{eff['sans_consentement']} sans consentement) : rien à analyser, aucun chiffre ne sera produit"
        )
    obs = notes(reponses, fiches)
    evaluateurs = sorted({o["evaluateur"] for o in obs})
    L = []
    if test_only:
        L += ["> **DONNÉES FICTIVES — TEST UNIQUEMENT. Ces chiffres ne sont pas des résultats de l'étude.**", ""]
    L += [
        "# Étude d'utilité · résultats (Lot C, Platinum)",
        "",
        f"Source : `{source}` (export du formulaire, hors Git). Script : `scripts/lot_c/analyze_responses.py`.",
        f"Effectifs : {eff['recues']} réponse(s) reçue(s), {eff['sans_consentement']} sans consentement (exclues), "
        f"{eff['doublons_remplaces']} doublon(s) d'identifiant remplacé(s), **{eff['analysees']} évaluateur(s) "
        f"analysé(s)** ; {len(obs)} couple(s) évaluateur × fiche notés.",
        "",
        "## 1. Par critère (toutes fiches)",
        "",
        "| Critère | n | Moyenne ± écart-type | Médiane | Min-max |",
        "|---|---|---|---|---|",
    ]
    for titre, cle in CRITERES.items():
        L.append(_ligne_resume(titre, resume([o[cle] for o in obs if o[cle] is not None])))
    L += ["", "## 2. Par fiche", ""]
    for titre, cle in CRITERES.items():
        L += [f"**{titre}**", "", "| Fiche | n | Moyenne ± écart-type | Médiane | Min-max |", "|---|---|---|---|---|"]
        for f in fiches:
            L.append(_ligne_resume(f, resume([o[cle] for o in obs if o["fiche"] == f and o[cle] is not None])))
        L.append("")
    n_fiches_notees = len(obs)
    L += [
        "## 3. Erreurs relevées",
        "",
        "| Type d'erreur | Fiches où il est coché | % des fiches notées |",
        "|---|---|---|",
    ]
    for e in ERREURS:
        k = sum(1 for o in obs if e in o["erreurs"])
        L.append(f"| {e} | {k} | {_fmt(100 * k / n_fiches_notees if n_fiches_notees else None, 0)} % |")
    k = sum(1 for o in obs if o["erreur_autre"])
    L.append(f"| Autre (texte libre) | {k} | {_fmt(100 * k / n_fiches_notees if n_fiches_notees else None, 0)} % |")
    L += ["", "## 4. Accord inter-évaluateurs", ""]
    if len(evaluateurs) < MIN_EVALUATEURS_ACCORD:
        L.append(
            f"Non calculé : {len(evaluateurs)} évaluateur(s), il en faut au moins {MIN_EVALUATEURS_ACCORD} "
            "(protocole, section 7)."
        )
    else:
        L += ["| Critère | Alpha de Krippendorff (ordinal) |", "|---|---|"]
        for titre, cle in (("Utilité", "utilite"), ("Exactitude", "exactitude")):
            unites: dict[str, dict[str, float]] = {}
            for o in obs:
                if o[cle] is not None:
                    unites.setdefault(o["fiche"], {})[o["evaluateur"]] = o[cle]
            L.append(f"| {titre} | {_fmt(alpha_krippendorff_ordinal(unites))} |")
        L += ["", f"{len(fiches)} fiches seulement : estimation très instable, descriptive (protocole, section 7)."]
    n_com = sum(1 for o in obs if o["commentaire"]) + sum(1 for r in reponses if r.get("Commentaire final", ""))
    L += [
        "",
        "## 5. Commentaires",
        "",
        f"{n_com} commentaire(s) libre(s), à relire et anonymiser à la main avant toute citation (fichier hors Git) ; "
        "synthèse qualitative par thèmes dans `docs/lot_c_etude_utilite/section_rapport.md`.",
        "",
        "![Notes par fiche](resultats.png)",
    ]
    donnees = {"fiches": fiches, "obs": obs, "reponses": reponses}
    return L, donnees


def graphique(donnees: dict[str, Any], chemin: Path, test_only: bool = False) -> None:
    """Notes d'utilité et d'exactitude par fiche : un point par évaluateur, trait horizontal = médiane."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fiches = donnees["fiches"]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
    for ax, (titre, cle) in zip(axes, (("Utilité", "utilite"), ("Exactitude", "exactitude")), strict=True):
        for i, f in enumerate(fiches):
            vals = [o[cle] for o in donnees["obs"] if o["fiche"] == f and o[cle] is not None]
            if vals:
                decal = [(j - (len(vals) - 1) / 2) * 0.06 for j in range(len(vals))]
                ax.scatter([i + d for d in decal], vals, color="#3b6ea5", s=28, zorder=3)
                ax.hlines(statistics.median(vals), i - 0.25, i + 0.25, color="#222222", lw=2)
        ax.set_xticks(range(len(fiches)), fiches)
        ax.set_ylim(0.5, 5.5)
        ax.set_yticks(range(1, 6))
        ax.set_title(titre)
        ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("Note (1 à 5)")
    titre = "Notes par fiche (point = évaluateur, trait = médiane)"
    fig.suptitle(("DONNÉES FICTIVES — TEST UNIQUEMENT · " if test_only else "") + titre, fontsize=10)
    fig.tight_layout()
    fig.savefig(chemin, dpi=150)
    plt.close(fig)


def ecrire_commentaires(donnees: dict[str, Any], chemin: Path) -> int:
    """Commentaires bruts (hors Git) pour la synthèse qualitative ; renvoie leur nombre."""
    lignes = ["# Commentaires bruts à relire (NE PAS VERSER AU DÉPÔT)", ""]
    for o in donnees["obs"]:
        if o["commentaire"]:
            lignes.append(f"- {o['evaluateur']} · {o['fiche']} : {o['commentaire']}")
    for r in donnees["reponses"]:
        if r.get("Commentaire final", ""):
            lignes.append(f"- {r.get(COL_ID, '')} · final : {r['Commentaire final']}")
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    return len(lignes) - 2


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv", type=Path, help="export CSV du Google Form (hors Git, par exemple data/lot_c/…)")
    ap.add_argument("--sortie", type=Path, default=SORTIE, help="dossier du rapport et du graphique")
    ap.add_argument("--commentaires", type=Path, default=COMMENTAIRES, help="fichier des commentaires (hors Git)")
    ap.add_argument("--fixture-test", action="store_true", help="autorise la fixture TEST_ONLY (tests seulement)")
    a = ap.parse_args(argv)

    test_only = "TEST_ONLY" in a.csv.name
    if test_only and not a.fixture_test:
        print(f"Refusé : {a.csv.name} est une fixture de test (données fictives), exclue de toute analyse finale.")
        return 2
    sortie = a.sortie.resolve()
    if test_only and (sortie == DOSSIER_ETUDE.resolve() or DOSSIER_ETUDE.resolve() in sortie.parents):
        print("Refusé : une analyse de la fixture TEST_ONLY ne s'écrit jamais dans docs/lot_c_etude_utilite/.")
        return 2
    if not a.csv.exists():
        print(f"Refusé : fichier introuvable : {a.csv}")
        return 2
    try:
        lignes, donnees = analyser(lire_csv(a.csv), a.csv.as_posix(), test_only)
    except AnalyseImpossible as e:
        print(f"Analyse impossible : {e}.")
        return 2
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / "resultats.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    graphique(donnees, sortie / "resultats.png", test_only)
    n = ecrire_commentaires(donnees, a.commentaires)
    print(f"-> {sortie / 'resultats.md'}, {sortie / 'resultats.png'} ; {n} commentaire(s) -> {a.commentaires}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
