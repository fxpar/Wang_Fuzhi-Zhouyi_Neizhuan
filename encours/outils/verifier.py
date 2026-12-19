"""Vérifie la traduction d'un morceau (chiffres seulement, le texte n'est pas affiché).

Usage : python -I -X utf8 encours/outils/verifier.py 5a-01 [5a-02 …]

- le chinois du morceau (encours/decoupage/<id>.txt) doit se retrouver en entier,
  dans l'ordre, dans les lignes zh: et les titres de encours/traduction/<id>.md ;
  un caractère restitué entre 〔 〕 (absent de la source) est ignoré dans cette comparaison ;
- syntaxe de outils/SYNTAXE.md : segments bien fermés, lignes zh/py/fr,
  pas de chinois nu dans les lignes fr:, accolades équilibrées.
"""
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
ENCOURS = os.path.dirname(ICI)
BLANC = re.compile(r"\s+")
RESTITUE = re.compile(r"〔[^〔〕]*〕")
# Fautes de la source corrigées d'après l'édition gravée (texte sans blancs : avant -> après)
CORRECTIONS = {"5a-09": [("處享用衝", "處用衝")]}


def verifier(ident):
    src = open(os.path.join(ENCOURS, "decoupage", ident + ".txt"), encoding="utf-8").read()
    chemin = os.path.join(ENCOURS, "traduction", ident + ".md")
    if not os.path.exists(chemin):
        return f"{ident}: pas encore traduit"
    dst = open(chemin, encoding="utf-8").read()
    zh = []
    for l in dst.split("\n"):
        if l.startswith("zh: "):
            zh.append(l[4:])
        elif l.startswith("#"):
            zh += re.findall(r"\{\{(?:sy:[^|}]*\| )?zh:([^|}]*)", l)
    a = BLANC.sub("", src)
    for x, y in CORRECTIONS.get(ident, []):
        a = a.replace(x, y)
    b = BLANC.sub("", RESTITUE.sub("", "".join(zh)))
    r = {}
    r["chinois_identique"] = a == b
    if a != b:
        i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
        r["premier_ecart_position"] = i
        r["longueurs"] = f"{len(a)}/{len(b)}"
    inside = False
    mal = 0
    hors = 0
    for l in dst.split("\n"):
        if l.startswith(":::"):
            inside = l.strip() != ":::"
            continue
        if inside and not re.match(r"^(zh|py|fr): ", l):
            mal += 1
        if not inside and l.strip() and not re.match(r"^(#|---|<!--|\+\+\+)", l):
            hors += 1
    r["lignes_mal_formees"] = mal
    r["lignes_hors_segment"] = hors
    nu = 0
    for l in re.findall(r"^fr: (.*)$", dst, re.M):
        if re.search(r"[㐀-鿿]", re.sub(r"\{\{.*?\}\}|\{[^{}]*\}", "", l)):
            nu += 1
    r["fr_avec_chinois_nu"] = nu
    r["accolades_desequilibrees"] = sum(1 for l in dst.split("\n") if l.count("{") != l.count("}"))
    r["restitutions"] = len(RESTITUE.findall("".join(zh)))
    r["segments"] = len(re.findall(r"^::: \w+$", dst, re.M))
    return ident + ": " + " ".join(f"{k}={v}" for k, v in r.items())


if __name__ == "__main__":
    for ident in sys.argv[1:]:
        print(verifier(ident))
