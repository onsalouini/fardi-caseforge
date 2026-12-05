"""LOT D (Platinum) : calibration de XLM-R v4.1 et généralisation à un second jeu.

Exigence Platinum « calibration + généralisation à un second jeu / langue » (répartition du 05/12/2026).

Deux étapes :

1. Sur Kaggle (GPU), pour chaque graine 13, 42, 2026 : entraîner XLM-R v4.1 exactement comme au Gold
   (``generation/ablation_textes_libres.py``, bornes ponctuation), puis exporter les logits des sous-mots sur trois
   jeux, sans jamais lire le test gelé :
   - ``dev``      : le dev principal (``data/final/dev.jsonl``), 9 étiquettes ;
   - ``externe``  : le dev externe (15 % d'``externe_train``, ``data/lotb/externe_dev_ids.json``), ORG / PERSONNE /
     SITE seulement ; jamais vu à l'entraînement de XLM-R v4.1 (entraîné sans ``--externe``) ;
   - ``tunisien`` : les 60 passages tunisiens annotés par des humains (``data/lotb/tunisien``), réservés à
     l'évaluation (second « langue » : dialecte, arabizi).

       python generation/calibration_xlmr.py kaggle --seed 13        # puis 42 et 2026 (~10 min par graine, T4)

2. En local (CPU, sans GPU) : ``python generation/calibration_xlmr.py analyser`` relit les logits
   (``reports/predictions/lot_d_platinum/``) et écrit ``reports/lot_d_platinum_calibration.md`` et la figure
   ``reports/figures/lot_d_platinum_fiabilite.png``.

Méthode (fixée avant la mesure) :
  - prédiction = argmax des sous-mots, décodage BIO puis bornes « ponctuation » (comme le modèle Gold) ; F1 par le
    harnais officiel, mode token (``caseforge.eval.ner_metrics.evaluate``, ``absents_vides=True``) ;
  - confiance d'un sous-mot = probabilité maximale (softmax) ; confiance d'une entité prédite = moyenne des
    confiances des sous-mots qu'elle recouvre ; une entité est juste si son span de mots et son étiquette
    figurent dans le gold (même règle que le mode token) ;
  - ECE à 15 classes de largeur égale, au niveau des entités (métrique principale : c'est la confiance qui
    servirait à trier les entités à relire) et des sous-mots (secondaire), plus le score de Brier et la NLL ;
  - scaling de température : une seule température T qui minimise la NLL des sous-mots du dev. Pour ne pas mesurer
    sur les données d'ajustement, T est ajustée par **validation croisée à 2 plis par document** sur le dev (T du
    pli A appliquée au pli B, et inversement) ; la T ajustée sur tout le dev est appliquée telle quelle aux jeux
    ``externe`` et ``tunisien`` (transfert de la calibration). T ne change pas l'argmax : la F1 ne bouge pas ;
  - sur ``externe``, les logits des 6 étiquettes non annotées sont masqués (comme à l'entraînement avec
    ``labels_couverts``) ;
  - 3 graines : moyenne ± écart-type ; ventilations par étiquette, langue (``doc_lang``) et source.
"""

from __future__ import annotations

import argparse
import gzip
import json
import math
import os
import random
import sys
from collections import defaultdict
from collections.abc import Iterable, Sequence
from pathlib import Path
from statistics import mean, pstdev
from typing import Any

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))

from caseforge.labels import LABELS  # noqa: E402

GRAINES = (13, 42, 2026)
JEUX = ("dev", "externe", "tunisien")
TAGS = ["O"] + [f"{b}-{lab}" for lab in LABELS for b in ("B", "I")]
T2I = {t: i for i, t in enumerate(TAGS)}
N_CLASSES = 15
DOSSIER = Path("reports/predictions/lot_d_platinum")
RAPPORT = Path("reports/lot_d_platinum_calibration.md")
FIGURE = Path("reports/figures/lot_d_platinum_fiabilite.png")
TUNISIEN = Path("data/lotb/tunisien/tunisien.jsonl")


# ------------------------------------------------------------------------------------------- données
def charger_jeu(jeu: str) -> list[dict]:
    """Passages gold d'un jeu de mise au point (jamais le test gelé)."""
    from cfdata.common import read_jsonl

    if jeu == "dev":
        from caseforge.eval.data import charger_dev

        return charger_dev()
    if jeu == "externe":
        from caseforge.eval.externe_dev import charger_dev_externe

        return charger_dev_externe()
    if jeu == "tunisien":
        return read_jsonl(str(TUNISIEN))
    raise ValueError(f"jeu inconnu : {jeu}")


def couvertes(row: dict) -> set[str]:
    """Étiquettes annotées dans un passage (toutes, sauf pour les corpus externes)."""
    c = row.get("labels_couverts")
    if c in (None, "tous"):
        return set(LABELS)
    return set(c.split(",") if isinstance(c, str) else c)


def fichier_logits(jeu: str, graine: int) -> Path:
    return DOSSIER / f"logits_{jeu}_s{graine}.jsonl.gz"


# ------------------------------------------------------------------------------------------- calculs purs
def softmax(logits: Sequence[float], temperature: float = 1.0) -> list[float]:
    """Softmax d'un vecteur de logits divisés par la température (stable numériquement)."""
    z = [v / temperature for v in logits]
    m = max(z)
    ex = [math.exp(v - m) for v in z]
    s = sum(ex)
    return [v / s for v in ex]


def masquer(logits: Sequence[float], ok: set[str]) -> list[float]:
    """Met à -1e4 les logits des tags dont l'étiquette n'est pas annotée dans le passage."""
    return [v if t == "O" or t[2:] in ok else -1e4 for t, v in zip(TAGS, logits, strict=True)]


def ece(confiances: Sequence[float], justes: Sequence[bool], n_classes: int = N_CLASSES) -> float:
    """Expected Calibration Error : moyenne pondérée de |exactitude − confiance| sur des classes de largeur égale."""
    if not confiances:
        return float("nan")
    paniers: dict[int, list[tuple[float, bool]]] = defaultdict(list)
    for c, j in zip(confiances, justes, strict=True):
        paniers[min(int(c * n_classes), n_classes - 1)].append((c, j))
    n = len(confiances)
    return sum(len(p) / n * abs(mean(j for _, j in p) - mean(c for c, _ in p)) for p in paniers.values())


def fiabilite(confiances: Sequence[float], justes: Sequence[bool], n_classes: int = N_CLASSES) -> list[dict]:
    """Points du diagramme de fiabilité : par classe, effectif, confiance moyenne, exactitude."""
    paniers: dict[int, list[tuple[float, bool]]] = defaultdict(list)
    for c, j in zip(confiances, justes, strict=True):
        paniers[min(int(c * n_classes), n_classes - 1)].append((c, j))
    return [
        {"classe": k, "n": len(p), "confiance": mean(c for c, _ in p), "exactitude": mean(j for _, j in p)}
        for k, p in sorted(paniers.items())
    ]


def brier(confiances: Sequence[float], justes: Sequence[bool]) -> float:
    """Score de Brier binaire de la confiance (plus bas = mieux)."""
    return mean((c - j) ** 2 for c, j in zip(confiances, justes, strict=True)) if confiances else float("nan")


def auroc(confiances: Sequence[float], justes: Sequence[bool]) -> float:
    """Probabilité qu'une entité juste ait une confiance plus haute qu'une entité fausse (0,5 = hasard)."""
    paires = sorted(zip(confiances, justes, strict=True))
    n_pos = sum(justes)
    n_neg = len(paires) - n_pos
    if not n_pos or not n_neg:
        return float("nan")
    rang, somme, i = 1, 0.0, 0
    while i < len(paires):  # rangs moyens en cas d'égalité (Mann-Whitney)
        k = i
        while k < len(paires) and paires[k][0] == paires[i][0]:
            k += 1
        moyen = rang + (k - i - 1) / 2
        somme += moyen * sum(j for _, j in paires[i:k])
        rang += k - i
        i = k
    return (somme - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)


def nll(sous_mots: Sequence[tuple[Sequence[float], int]], temperature: float) -> float:
    """NLL moyenne du tag gold des sous-mots (logits, indice du tag gold) à une température donnée."""
    tot = 0.0
    for logits, g in sous_mots:
        z = [v / temperature for v in logits]
        m = max(z)
        tot -= z[g] - m - math.log(sum(math.exp(v - m) for v in z))
    return tot / max(1, len(sous_mots))


def ajuster_temperature(
    sous_mots: Sequence[tuple[Sequence[float], int]], bas: float = 0.25, haut: float = 10.0
) -> float:
    """Température qui minimise la NLL (recherche par section dorée sur log T ; la NLL est convexe en 1/T)."""
    a, b = math.log(bas), math.log(haut)
    phi = (math.sqrt(5) - 1) / 2
    c, d = b - phi * (b - a), a + phi * (b - a)
    fc, fd = nll(sous_mots, math.exp(c)), nll(sous_mots, math.exp(d))
    for _ in range(40):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - phi * (b - a)
            fc = nll(sous_mots, math.exp(c))
        else:
            a, c, fc = c, d, fd
            d = a + phi * (b - a)
            fd = nll(sous_mots, math.exp(d))
    return math.exp((a + b) / 2)


def plis_par_document(doc_ids: Iterable[str], graine: int = 42) -> tuple[set[str], set[str]]:
    """Deux plis disjoints de documents (tirage déterministe, graine fixée)."""
    docs = sorted(set(doc_ids))
    random.Random(graine).shuffle(docs)
    return set(docs[::2]), set(docs[1::2])


def decoder(texte: str, offsets: Sequence[Sequence[int]], probas: Sequence[Sequence[float]]) -> list[dict]:
    """Argmax des sous-mots -> spans BIO -> bornes « ponctuation » (comme le modèle Gold) ; confiance par entité."""
    from caseforge.models.bornes_xlmr import post_traiter
    from caseforge.models.xlmr_ner import spans_depuis_sous_mots

    offs = [tuple(o) for o in offsets]
    tags = [TAGS[max(range(len(p)), key=p.__getitem__)] for p in probas]
    spans = post_traiter(texte, spans_depuis_sous_mots(texte, offs, tags), ponctuation=True, mots=False)
    conf = [max(p) for p in probas]
    for sp in spans:
        vals = [c for (s, e), c in zip(offs, conf, strict=True) if s < e and s < sp["end"] and e > sp["start"]]
        sp["confiance"] = mean(vals) if vals else 0.0
    return spans


def entite_juste(texte: str, sp: dict, gold_mots: set[tuple[int, int, str]]) -> bool:
    """Vrai si le span de mots et l'étiquette de l'entité prédite figurent dans le gold (règle du mode token)."""
    from caseforge.eval.ner_metrics import entites_mots, tags_mots

    ents = entites_mots(tags_mots(texte, [(sp["start"], sp["end"], sp["label"])]))
    return bool(ents) and ents <= gold_mots


def langue_passage(row: dict) -> str:
    return row.get("doc_lang") or row.get("lang") or "?"


def source_passage(jeu: str, row: dict) -> str:
    if jeu == "dev":
        return row["doc_id"][:3].rstrip("_")
    if jeu == "externe":
        return row.get("source_id", row["doc_id"].split("_")[0])
    return row.get("ecriture", "?")


# ------------------------------------------------------------------------------------------- Kaggle (GPU)
def exporter_logits(graine: int, modele: Path) -> None:
    """Logits des sous-mots (arrondis à 2 décimales) des trois jeux, pour une graine."""
    import torch
    from transformers import AutoModelForTokenClassification, AutoTokenizer

    tok = AutoTokenizer.from_pretrained(modele)
    model = AutoModelForTokenClassification.from_pretrained(modele).eval()
    if torch.cuda.is_available():
        model = model.cuda()
    DOSSIER.mkdir(parents=True, exist_ok=True)
    for jeu in JEUX:
        with gzip.open(fichier_logits(jeu, graine), "wt", encoding="utf-8") as f:
            for r in charger_jeu(jeu):
                enc = tok(r["text"], truncation=True, max_length=256, return_offsets_mapping=True, return_tensors="pt")
                off = enc.pop("offset_mapping")[0].tolist()
                with torch.no_grad():
                    lg = model(**{k: v.to(model.device) for k, v in enc.items()}).logits[0].float().cpu().tolist()
                garde = [i for i, (s, e) in enumerate(off) if s < e]
                f.write(
                    json.dumps(
                        {
                            "passage_id": r["passage_id"],
                            "offsets": [off[i] for i in garde],
                            "logits": [[round(v, 2) for v in lg[i]] for i in garde],
                        }
                    )
                    + "\n"
                )
        print(f"-> {fichier_logits(jeu, graine)}")


def kaggle(graine: int) -> None:
    """Entraîne XLM-R v4.1 (réglages Gold) pour une graine, exporte les logits, puis supprime le modèle (1,1 Go)."""
    import shutil

    import ablation_textes_libres

    ablation_textes_libres.entrainer(graine, garder_modele=True)
    modele = Path(f"runs/xlmr_v41_s{graine}/meilleur")
    exporter_logits(graine, modele)
    shutil.rmtree(modele.parent, ignore_errors=True)


# ------------------------------------------------------------------------------------------- analyse (CPU)
def lire_logits(jeu: str, graine: int) -> dict[str, dict]:
    with gzip.open(fichier_logits(jeu, graine), "rt", encoding="utf-8") as f:
        return {d["passage_id"]: d for d in map(json.loads, f)}


def analyser_graine(jeu: str, graine: int, gold: list[dict], temperature: float = 1.0) -> dict[str, Any]:
    """Prédictions, F1 (harnais officiel) et éléments de calibration d'un jeu pour une graine et une température."""
    from caseforge.eval.ner_metrics import entites_mots, evaluate, tags_mots
    from caseforge.models.xlmr_ner import etiquettes_sous_mots

    logits = lire_logits(jeu, graine)
    preds, entites, sous_mots = [], [], []
    for r in gold:
        d = logits[r["passage_id"]]
        ok = couvertes(r)
        lg = [masquer(v, ok) for v in d["logits"]] if ok != set(LABELS) else d["logits"]
        probas = [softmax(v, temperature) for v in lg]
        spans = [sp for sp in decoder(r["text"], d["offsets"], probas) if sp["label"] in ok]
        preds.append(
            {"passage_id": r["passage_id"], "entities": [{k: sp[k] for k in ("start", "end", "label")} for sp in spans]}
        )
        gold_mots = entites_mots(tags_mots(r["text"], [(e["start"], e["end"], e["label"]) for e in r["entities"]]))
        meta = {"doc_id": r["doc_id"], "langue": langue_passage(r), "source": source_passage(jeu, r)}
        for sp in spans:
            entites.append(
                {
                    **meta,
                    "label": sp["label"],
                    "confiance": sp["confiance"],
                    "juste": entite_juste(r["text"], sp, gold_mots),
                }
            )
        gtags = etiquettes_sous_mots([tuple(o) for o in d["offsets"]], r["entities"])
        for v, p, g in zip(lg, probas, gtags, strict=True):
            if g != -100:
                sous_mots.append(
                    {
                        **meta,
                        "logits": v,
                        "gold": g,
                        "confiance": max(p),
                        "juste": max(range(len(p)), key=p.__getitem__) == g,
                    }
                )
    res = evaluate(gold, preds, absents_vides=True)
    return {"evaluation": res, "predictions": preds, "entites": entites, "sous_mots": sous_mots}


def resume_calibration(entites: list[dict], sous_mots: list[dict]) -> dict[str, float]:
    ce, je = [e["confiance"] for e in entites], [e["juste"] for e in entites]
    cs, js = [s["confiance"] for s in sous_mots], [s["juste"] for s in sous_mots]
    return {
        "ece_entites": ece(ce, je),
        "auroc_entites": auroc(ce, je),
        "brier_entites": brier(ce, je),
        "confiance_entites": mean(ce) if ce else float("nan"),
        "exactitude_entites": mean(je) if je else float("nan"),
        "ece_sous_mots": ece(cs, js),
        "n_entites": len(entites),
        "n_sous_mots": len(sous_mots),
    }


def calibration_croisee(graine: int, gold: list[dict]) -> dict[str, Any]:
    """Dev : T ajustée sur un pli de documents, mesurée sur l'autre ; renvoie aussi la T ajustée sur tout le dev."""
    brut = analyser_graine("dev", graine, gold)
    pli_a, pli_b = plis_par_document(r["doc_id"] for r in gold)
    t = {}
    for nom, pli in (("A", pli_a), ("B", pli_b)):
        t[nom] = ajuster_temperature([(s["logits"], s["gold"]) for s in brut["sous_mots"] if s["doc_id"] in pli])
    t_dev = ajuster_temperature([(s["logits"], s["gold"]) for s in brut["sous_mots"]])
    # T du pli A appliquée aux documents du pli B, et inversement
    calib_b = analyser_graine("dev", graine, [r for r in gold if r["doc_id"] in pli_b], t["A"])
    calib_a = analyser_graine("dev", graine, [r for r in gold if r["doc_id"] in pli_a], t["B"])
    return {
        "brut": brut,
        "t_plis": t,
        "t_dev": t_dev,
        "calibre": {
            "entites": calib_a["entites"] + calib_b["entites"],
            "sous_mots": calib_a["sous_mots"] + calib_b["sous_mots"],
        },
    }


def f1_token(res: dict) -> dict[str, Any]:
    t = res["token"]
    return {
        "micro": t["global"]["micro"]["f1"],
        "par_etiquette": {k: v["f1"] for k, v in t["par_etiquette"].items()},
        "support": {k: v["support_gold"] for k, v in t["par_etiquette"].items()},
    }


def f1_groupe(gold: list[dict], preds_eval: dict, cle) -> dict[str, float]:
    """F1 micro (mode token) par groupe de passages (langue, source…)."""
    from caseforge.eval.ner_metrics import micro_f1, passage_counts, sum_counts

    pcs = {pc.passage_id: pc for pc in passage_counts(gold, preds_eval)}
    groupes: dict[str, list] = defaultdict(list)
    for r in gold:
        groupes[cle(r)].append(pcs[r["passage_id"]].counts["token"])
    return {g: micro_f1(sum_counts(c)) for g, c in sorted(groupes.items())}


def agreger(valeurs: list[float]) -> str:
    v = [x for x in valeurs if not math.isnan(x)]
    return f"{mean(v):.3f} ± {pstdev(v):.3f}" if v else "—"


def analyser() -> str:
    """Analyse CPU des logits des 3 graines : rapport Markdown et diagramme de fiabilité."""
    manquants = [str(fichier_logits(j, g)) for j in JEUX for g in GRAINES if not fichier_logits(j, g).exists()]
    if manquants:
        raise SystemExit("Logits manquants (étape Kaggle) : " + ", ".join(manquants))
    golds = {j: charger_jeu(j) for j in JEUX}
    par_graine: dict[int, dict[str, Any]] = {}
    for g in GRAINES:
        cc = calibration_croisee(g, golds["dev"])
        out = {"dev": cc}
        for j in ("externe", "tunisien"):
            out[j] = {"brut": analyser_graine(j, g, golds[j]), "calibre": analyser_graine(j, g, golds[j], cc["t_dev"])}
        par_graine[g] = out
        print(f"graine {g} : T dev = {cc['t_dev']:.2f}", flush=True)
    texte = rediger(par_graine, golds)
    RAPPORT.write_text(texte, encoding="utf-8")
    figure(par_graine)
    return texte


def rediger(pg: dict[int, dict[str, Any]], golds: dict[str, list[dict]]) -> str:
    G = list(pg)
    L = [
        "# Lot D · Platinum : calibration de XLM-R v4.1 et généralisation à un second jeu",
        "",
        "XLM-R v4.1 (train v4 + textes libres v4, bornes ponctuation : le modèle NER du Gold) ré-entraîné sur Kaggle "
        "pour 3 graines (13, 42, 2026) ; logits exportés, analyse sur CPU : "
        "`python generation/calibration_xlmr.py analyser`. Jeux : **dev** (162 passages, 9 étiquettes), **dev "
        "externe** (15 % d'`externe_train`, ORG / PERSONNE / SITE, jamais vu à l'entraînement), **tunisien** (60 "
        "passages annotés par des humains, réservés à l'évaluation). Le test gelé n'est pas lu. Moyenne ± "
        "écart-type sur les 3 graines.",
        "",
        "## 1. Généralisation : F1 (harnais officiel, mode token)",
        "",
        "| Jeu | F1 micro | Étiquettes évaluées |",
        "|---|---|---|",
    ]
    for j in JEUX:
        cle = "brut"
        v = [f1_token(pg[g][j][cle]["evaluation"])["micro"] for g in G]
        etiq = "9" if j != "externe" else "ORG, PERSONNE, SITE"
        L.append(f"| {j} | {agreger(v)} | {etiq} |")
    L += [
        "",
        "### Par étiquette (F1, effectif gold)",
        "",
        "| Étiquette | dev | externe | tunisien |",
        "|---|---|---|---|",
    ]
    for lab in LABELS:
        cells = []
        for j in JEUX:
            vals = [f1_token(pg[g][j]["brut"]["evaluation"]) for g in G]
            sup = vals[0]["support"].get(lab, 0)
            cells.append(f"{agreger([v['par_etiquette'].get(lab, 0.0) for v in vals])} (n={sup})" if sup else "—")
        L.append(f"| {lab} | " + " | ".join(cells) + " |")
    for j, nom_cle, cle in (
        ("dev", "langue", langue_passage),
        ("dev", "source", lambda r: source_passage("dev", r)),
        ("externe", "source", lambda r: source_passage("externe", r)),
        ("externe", "langue", langue_passage),
        ("tunisien", "écriture", lambda r: source_passage("tunisien", r)),
    ):
        par = [f1_groupe(golds[j], preds_depuis(pg[g][j]["brut"], golds[j]), cle) for g in G]
        L += ["", f"### {j} · par {nom_cle} (F1 micro)", "", "| Groupe | F1 | Passages |", "|---|---|---|"]
        n = defaultdict(int)
        for r in golds[j]:
            n[cle(r)] += 1
        for grp in par[0]:
            L.append(f"| {grp} | {agreger([p[grp] for p in par])} | {n[grp]} |")
    L += [
        "",
        "## 2. Calibration (ECE à 15 classes ; entités = métrique principale)",
        "",
        "Dev : température ajustée par validation croisée à 2 plis par document (jamais mesurée sur ses propres "
        "documents). Externe et tunisien : température ajustée sur tout le dev, appliquée telle quelle.",
        "",
        "| Jeu | T | ECE entités avant | ECE entités après | Brier entités avant → après | Confiance / exactitude "
        "(avant) | ECE sous-mots avant → après |",
        "|---|---|---|---|---|---|---|",
    ]
    for j in JEUX:
        av = [resume_calibration(pg[g][j]["brut"]["entites"], pg[g][j]["brut"]["sous_mots"]) for g in G]
        ap = [resume_calibration(pg[g][j]["calibre"]["entites"], pg[g][j]["calibre"]["sous_mots"]) for g in G]
        t = [pg[g]["dev"]["t_dev"] for g in G]
        L.append(
            f"| {j} | {agreger(t)} | {agreger([a['ece_entites'] for a in av])} | "
            f"{agreger([a['ece_entites'] for a in ap])} | {agreger([a['brier_entites'] for a in av])} → "
            f"{agreger([a['brier_entites'] for a in ap])} | {agreger([a['confiance_entites'] for a in av])} / "
            f"{agreger([a['exactitude_entites'] for a in av])} | {agreger([a['ece_sous_mots'] for a in av])} → "
            f"{agreger([a['ece_sous_mots'] for a in ap])} |"
        )
    L += [
        "",
        "**Exploratoire (non prévu au protocole du 05/12)** : la confiance sépare-t-elle les entités justes des "
        "fausses ? AUROC des entités, confiance avant scaling : "
        + " ; ".join(
            f"{j} {agreger([resume_calibration(pg[g][j]['brut']['entites'], [])['auroc_entites'] for g in G])}"
            for j in JEUX
        )
        + " (0,5 = hasard, 1 = séparation parfaite).",
    ]
    L += [
        "",
        "Températures des plis du dev : "
        + " ; ".join(
            f"graine {g} : A {pg[g]['dev']['t_plis']['A']:.2f}, B {pg[g]['dev']['t_plis']['B']:.2f}" for g in G
        )
        + ".",
    ]
    for j, nom_cle, cle in (
        ("dev", "étiquette", "label"),
        ("dev", "langue", "langue"),
        ("dev", "source", "source"),
        ("externe", "source", "source"),
        ("tunisien", "écriture", "source"),
    ):
        L += [
            "",
            f"### ECE entités · {j} · par {nom_cle} (avant → après)",
            "",
            "| Groupe | ECE avant | ECE après | Entités prédites |",
            "|---|---|---|---|",
        ]
        groupes = sorted({e[cle] for g in G for e in pg[g][j]["brut"]["entites"]})
        for grp in groupes:
            av = [ece(*_cj([e for e in pg[g][j]["brut"]["entites"] if e[cle] == grp])) for g in G]
            ap = [ece(*_cj([e for e in pg[g][j]["calibre"]["entites"] if e[cle] == grp])) for g in G]
            n = round(mean(sum(e[cle] == grp for e in pg[g][j]["brut"]["entites"]) for g in G))
            L.append(f"| {grp} | {agreger(av)} | {agreger(ap)} | {n} |")
    L += [
        "",
        f"![Diagramme de fiabilité]({Path(os.path.relpath(FIGURE, RAPPORT.parent)).as_posix()})",
        "",
        "## 3. Lecture",
        "",
        "Lecture, décision et limites : `docs/rapport_platinum_lot_d.md` (section du rapport, une page).",
    ]
    return "\n".join(L) + "\n"


def _cj(entites: list[dict]) -> tuple[list[float], list[bool]]:
    return [e["confiance"] for e in entites], [e["juste"] for e in entites]


def preds_depuis(analyse: dict, gold: list[dict]) -> list[dict]:
    """Prédictions au format commun, gardées par ``analyser_graine``."""
    return analyse["predictions"]


def figure(pg: dict[int, dict[str, Any]]) -> None:
    """Diagramme de fiabilité (entités, 3 graines réunies) : dev avant / après, externe et tunisien avant / après."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.3))
    for ax, j in zip(axes, JEUX, strict=True):
        for cle, nom, style in (("brut", "avant (T = 1)", "o-"), ("calibre", "après scaling", "s--")):
            ents = [e for g in pg for e in pg[g][j][cle]["entites"]]
            pts = [p for p in fiabilite(*_cj(ents)) if p["n"] >= 5]
            ax.plot([p["confiance"] for p in pts], [p["exactitude"] for p in pts], style, label=nom)
        ax.plot([0, 1], [0, 1], ":", color="grey", label="calibration parfaite")
        ax.set_title(j)
        ax.set_xlabel("confiance moyenne (classe)")
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
    axes[0].set_ylabel("exactitude des entités")
    axes[0].legend(loc="upper left", fontsize=8)
    fig.suptitle("XLM-R v4.1 · diagramme de fiabilité des entités (3 graines, classes de ≥ 5 entités)")
    fig.tight_layout()
    FIGURE.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURE, dpi=130)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]  # console Windows (cp1252)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sous = ap.add_subparsers(dest="etape", required=True)
    k = sous.add_parser("kaggle", help="entraîne une graine et exporte ses logits (GPU)")
    k.add_argument("--seed", type=int, required=True, choices=GRAINES)
    sous.add_parser("analyser", help="calibration et généralisation à partir des logits (CPU)")
    args = ap.parse_args()
    if args.etape == "kaggle":
        kaggle(args.seed)
    else:
        print(analyser())


if __name__ == "__main__":
    main()
