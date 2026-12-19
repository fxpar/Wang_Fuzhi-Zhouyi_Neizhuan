# Zhouyi (texte canonique seul) : matériaux

Dossier préparatoire pour une future traduction du *Zhouyi* (canon et Dix Ailes) consultable dans la liseuse, à laquelle la traduction du *Neizhuan* pourra renvoyer quand la lecture de Wang Fuzhi s'écarte de la lecture courante.

- `lecture-courante/` : les blocs `jing` du *Neizhuan* tels qu'ils étaient traduits le 19/12/2026, avant leur reprise selon la lecture de Wang Fuzhi. Ils suivent pour l'essentiel la lecture courante du texte et peuvent servir de premier jet, à vérifier.
- `ecarts-lecture-wang-fuzhi.tsv` : les passages où la lecture de Wang Fuzhi s'écarte de la lecture courante, relevés lors de la reprise des blocs `jing` (fichier, hexagramme, chinois, lecture courante, lecture de Wang Fuzhi, glose qui la justifie). Ce sont les endroits où poser un lien vers la future traduction indépendante.
- `markdown/zy1.md` à `zy8.md` : traduction indépendante du *Zhouyi* (texte reçu, canon, *Tuàn*, *Image* et, pour ䷀ ䷁, *Wényán*), lecture de Zhu Xi (*Zhouyi benyi*), écarts du *Zhengyi* en note, notes « Wang Fuzhi lit » reliées au *Neizhuan*. Un fichier par chapitre du *Neizhuan* (zy1 ↔ 1a … zy8 ↔ 4b), un identifiant par passage (`#zy-3-gua`, `#zy-3-2x`…) ; consultable dans la liseuse (`liseuse.html?ch=zy1`), reliée dans les deux sens aux blocs `jing` du *Neizhuan*. Sources des gloses (hors dépôt, `_sources-locales/`) : *Benyi* (原本周易本義, Siku) et *Zhengyi* (周易正義), Wikisource.
- `_sources-locales/` (hors dépôt) : texte chinois extrait du PDF 《周易》繁體拼音校讀本 de 方瞳子源 (2009), avec ses marques de variantes, par `outils/extrait_pdf_zhouyi.py`.
