"""Découpe le *Zhouyi Waizhuan* (volumes 1 à 7) en morceaux à traduire un par un.

Usage : python -I -X utf8 waizhuan/outils/decouper.py

- coupe à chaque hexagramme (volumes 1-4), chapitre « 第…章 » (5-6) ou
  traité (说卦传, 序卦传, 杂卦传 : 7) ;
- une section trop longue est recoupée à ses sous-parties « 一 », « 二 »…,
  puis, si besoin, entre deux paragraphes ;
- écrit waizhuan/decoupage/<id>.txt et waizhuan/decoupage/INDEX.tsv.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(ICI)
SOURCE = os.path.join(BASE, "original")
SORTIE = os.path.join(BASE, "decoupage")
VOLUMES = [str(v) for v in range(1, 8)]
CIBLE = 2000
MAXI = 3000

HEXAS = [l.split("\t")[1] for l in open(os.path.join(ICI, "hexagrammes.tsv"), encoding="utf-8").read().splitlines()[1:]]
NUM = re.compile(r"^[一二三四五六七八九十]{1,3}$")
CHAP = re.compile(r"^第[一二三四五六七八九十]+章$")
TRAITE = re.compile(r"^(说卦传|序卦传|杂卦传)$")


def est_titre(s):
    return s in HEXAS or CHAP.match(s) or TRAITE.match(s)


def paragraphes(chemin):
    with open(chemin, encoding="utf-8") as f:
        for n, l in enumerate(f.read().splitlines(), 1):
            s = l.strip()
            if s:
                yield n, s


def longueur(paras):
    return sum(len(s) for _, s in paras)


def sections(paras):
    cour = []
    for n, s in paras:
        if est_titre(s) and cour:
            yield cour
            cour = []
        cour.append((n, s))
    if cour:
        yield cour


def decouper(paras, cible):
    """Regroupe des unités (listes de paragraphes) en morceaux proches de la cible."""
    cour = []
    for u in paras:
        if cour and longueur(cour) + longueur(u) / 2 > cible:
            yield cour
            cour = []
        cour.extend(u)
    if cour:
        yield cour


def morceaux(section):
    total = longueur(section)
    if total <= MAXI:
        yield section
        return
    cible = total / max(2, round(total / CIBLE))
    # unités : une sous-partie numérotée ; sinon un paragraphe (titre collé au suivant)
    unites, cour = [], []
    for n, s in section:
        if NUM.match(s) and cour and not all(est_titre(x) or NUM.match(x) for _, x in cour):
            unites.append(cour)
            cour = []
        cour.append((n, s))
    unites.append(cour)
    fines = []
    for u in unites:
        if longueur(u) <= MAXI:
            fines.append(u)
        else:   # sous-partie trop longue : paragraphe par paragraphe
            tete = []
            for p in u:
                tete.append(p)
                if len(p[1]) > 30:
                    fines.append(tete)
                    tete = []
            if tete:
                fines[-1].extend(tete)
    yield from decouper(fines, cible)


def main():
    os.makedirs(SORTIE, exist_ok=True)
    index = ["id\tsection\tlignes\tcaracteres\tdebut"]
    for v in VOLUMES:
        paras = list(paragraphes(os.path.join(SOURCE, v + ".txt")))
        liste = []
        for sec in sections(paras):
            for m in morceaux(sec):
                if liste and longueur(m) < 300:
                    liste[-1].extend(m)   # fin de volume…
                else:
                    liste.append(list(m))
        if len(liste) > 1 and longueur(liste[0]) < 300:
            liste[0:2] = [liste[0] + liste[1]]   # titre du volume seul
        for k, m in enumerate(liste, 1):
            ident = f"{v}-{k:02d}"
            with open(os.path.join(SORTIE, ident + ".txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write("\n\n".join(s for _, s in m) + "\n")
            titres = " ".join(s for _, s in m if est_titre(s))
            index.append(f"{ident}\t{titres}\t{m[0][0]}-{m[-1][0]}\t{longueur(m)}\t{m[0][1][:14]}")
    with open(os.path.join(SORTIE, "INDEX.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(index) + "\n")
    print("\n".join(index))


if __name__ == "__main__":
    sys.exit(main())
