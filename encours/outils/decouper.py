"""Découpe les chapitres 4b, 5a-6b en morceaux à donner un par un à une IA.

Usage : python -I -X utf8 encours/outils/decouper.py

- coupe d'abord à chaque fin de chapitre du texte (« 右第…章 », « 右上篇 »…),
  et aux titres de section (序卦傳, 雜卦傳) ;
- un chapitre trop long est recoupé juste avant une ligne du texte classique
  (ligne courte suivie du commentaire), pour ne jamais séparer un passage
  de son commentaire ;
- écrit encours/decoupage/<id>.txt (texte brut, paragraphes séparés par une
  ligne vide) et encours/decoupage/INDEX.tsv.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(os.path.dirname(ICI))
SOURCE = os.path.join(RACINE, "original")
SORTIE = os.path.join(RACINE, "encours", "decoupage")
CHAPITRES = ["4b", "5a", "5b", "6a", "6b"]
CIBLE = 2000   # caractères visés par morceau
MAXI = 3000    # au-delà, on recoupe

FIN = re.compile(r"^右(第.+?章|上篇|下篇)")
SECTION = re.compile(r"^(序卦傳|雜卦傳)$")
# en-tête d'hexagramme du 4b, ex. « 巽　 巽上巽下 »
HEXA = re.compile(r"^(\S{1,2})\s+\S[上下]\S[上下]$")


def est_jing(ligne):
    """Ligne du texte classique (heuristique : courte, pas un commentaire)."""
    if len(ligne) > 80:
        return False
    return not re.match(r"^(右|“|此|謂|《周易內傳》|周易內傳|第.+章訖)", ligne)


def paragraphes(chemin):
    with open(chemin, encoding="utf-8") as f:
        for n, l in enumerate(f.read().splitlines(), 1):
            s = l.strip()
            if s:
                yield n, s


def sections(paras):
    """Coupe aux fins de chapitre et aux titres de section."""
    cour = []
    for n, s in paras:
        if (SECTION.match(s) or HEXA.match(s)) and cour:
            yield cour
            cour = []
        cour.append((n, s))
        if FIN.match(s):
            yield cour
            cour = []
    if cour:
        yield cour


def unites(section):
    """Passage classique + son commentaire ; le reste colle au précédent."""
    cour = []
    for i, (n, s) in enumerate(section):
        suivant = section[i + 1][1] if i + 1 < len(section) else ""
        debut = est_jing(s) and suivant and not est_jing(suivant)
        if debut and cour and not FIN.match(s):
            yield cour
            cour = []
        cour.append((n, s))
    if cour:
        yield cour


def longueur(paras):
    return sum(len(s) for _, s in paras)


def morceaux(section):
    if longueur(section) <= MAXI:
        yield section
        return
    us = list(unites(section))
    total = longueur(section)
    nb = max(2, round(total / CIBLE))
    cible = total / nb
    cour = []
    for u in us:
        if cour and longueur(cour) + longueur(u) / 2 > cible:
            yield cour
            cour = []
        cour.extend(u)
    if cour:
        # un dernier bout minuscule (fin de chapitre seule) rejoint le précédent
        yield cour


def main():
    os.makedirs(SORTIE, exist_ok=True)
    index = ["id\tchapitre\tlignes\tcaracteres\tdebut"]
    for ch in CHAPITRES:
        paras = list(paragraphes(os.path.join(SOURCE, ch + ".txt")))
        liste = []
        for sec in sections(paras):
            for m in morceaux(sec):
                if liste and longueur(m) < 300:
                    liste[-1].extend(m)   # titre final, fin de volume…
                else:
                    liste.append(list(m))
        if len(liste) > 1 and longueur(liste[0]) < 300:
            liste[0:2] = [liste[0] + liste[1]]   # titre du volume seul
        for k, m in enumerate(liste, 1):
            ident = f"{ch}-{k:02d}"
            with open(os.path.join(SORTIE, ident + ".txt"), "w", encoding="utf-8", newline="\n") as f:
                f.write("\n\n".join(s for _, s in m) + "\n")
            fins = [s for _, s in m if FIN.match(s)]
            etiquette = " ".join(re.match(r"^右([^。]*)", s).group(1) for s in fins)
            etiquette += " ".join(HEXA.match(s).group(1) for _, s in m if HEXA.match(s))
            index.append(f"{ident}\t{etiquette}\t{m[0][0]}-{m[-1][0]}\t{longueur(m)}\t{m[0][1][:18]}")
    with open(os.path.join(SORTIE, "INDEX.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(index) + "\n")
    print("\n".join(index))


if __name__ == "__main__":
    sys.exit(main())
