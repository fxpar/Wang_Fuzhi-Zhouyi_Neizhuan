# En cours : traduction des volumes 5 et 6 (Xici, Shuogua, Xugua, Zagua)

Rien de ce dossier n'est encore dans la liseuse.

## Ce que contiennent 5a à 6b

Ce ne sont plus des hexagrammes, mais les « Dix Ailes » commentées par Wang Fuzhi :

| Fichier | Contenu | Caractères |
| --- | --- | --- |
| 5a | 繫辭上傳 *Xici*, section supérieure, ch. 1 à 7 | 14 380 |
| 5b | 繫辭上傳 *Xici*, section supérieure, ch. 8 à 12 | 16 650 |
| 6a | 繫辭下傳 *Xici*, section inférieure, ch. 1 à 12 | 20 057 |
| 6b | 說卦傳 *Shuogua* (12 ch.), 序卦傳 *Xugua*, 雜卦傳 *Zagua* | 12 772 |

**4b** (䷸ 巽 à ䷿ 未濟), absent lui aussi de la liseuse, est traité ici avec la même méthode (découpage par hexagramme).

Les sources sont dans `original/` (identiques à celles de `Documents\_productions\yi jing\wang fuzhi zhou yi nei\original`). Le texte vient d'une conversion simplifié → traditionnel avec quelques fautes (佔 pour 占, 兇 pour 凶, 雲 pour 云, 系 pour 繫) et deux caractères manquants repérés (5a-01, 5a-02) : on garde le chinois tel quel et on le signale dans la traduction.

## Dossiers

- `decoupage/` : les 44 morceaux, texte chinois brut, à donner **un par un** à une IA (`INDEX.tsv` : lignes d'origine, taille).
- `traduction/` : un fichier `.md` par morceau, dans la syntaxe de la liseuse ([outils/SYNTAXE.md](../outils/SYNTAXE.md)).
- `outils/decouper.py` : refait le découpage. `outils/verifier.py 5a-01 …` : vérifie qu'aucun caractère chinois n'est perdu ni déplacé et que la syntaxe est bonne (n'affiche que des chiffres).
- [PLAN.md](PLAN.md) : le découpage et l'avancement.
- [REFUS.md](REFUS.md) : les morceaux que les modèles refusent ou coupent.
- [CONSIGNE-IA.md](CONSIGNE-IA.md) : le message à coller dans DeepSeek ou Claude.ai avec un morceau.

## Commandes

```
python -I -X utf8 encours/outils/decouper.py
python -I -X utf8 encours/outils/verifier.py 5a-01 5a-02
```
