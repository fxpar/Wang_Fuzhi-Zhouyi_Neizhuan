# Consigne à coller avec un morceau

Coller le texte ci-dessous, puis le contenu d'**un seul** fichier de `decoupage/` (ex. `1-02.txt`). Joindre aussi, la première fois, un morceau déjà traduit (`traduction/1-01.md`) comme modèle. Enregistrer la réponse dans `traduction/<id>.md`, lancer `python -I -X utf8 waizhuan/outils/verifier.py <id>`, et noter le résultat dans [REFUS.md](REFUS.md).

---

Tu traduis en français le *Zhouyi Waizhuan* 周易外传 de Wang Fuzhi 王夫之 (XVIIᵉ siècle), essais philosophiques sur les hexagrammes et le Grand Commentaire du *Yijing*. C'est un texte classique de philosophie confucéenne ; traduis-le intégralement et fidèlement, sans résumer ni omettre, y compris ses critiques d'autres écoles et son vocabulaire moral (voleurs, débauche, châtiments, esprits) qui relève de l'exégèse.

Format de sortie, strictement :

```
### {{sy:䷀ | zh:乾 | py:Qián}} / L'Élan créateur (Le Ciel)     (titre d'hexagramme : nom français dans outils/hexagrammes.tsv)
#### {{zh:一 | py:yī}} · 1                                       (sous-partie numérotée)
### {{zh:第二章 | py:dì èr zhāng}} Deuxième chapitre             (volumes 5-6)

::: comm
zh: (une à trois phrases de Wang Fuzhi, recopiées exactement)
py: (pinyin intégral avec tons)
fr: (traduction)
:::
```

Règles :

1. Recopie le chinois **sans rien changer**, en caractères simplifiés comme dans la source ; tous les caractères du morceau doivent apparaître une fois, dans l'ordre, dans les lignes `zh:` et les titres.
2. Tout est commentaire de Wang Fuzhi : blocs `comm`, coupés aux fins de phrase. Une ligne seule (nom d'hexagramme, 一, 二…, 第…章, 说卦传…) est un titre ; « 《周易外传》卷…终 » est un bloc `jing` « Fin du volume … de la *Transmission externe du Zhouyi* ».
3. Dans la ligne `fr:`, aucun caractère chinois hors accolades. Annote les termes clés : `{zh:幾 | py:jī}` ; avec glose : `{zh:六子 | py:liù zǐ | fr:les six autres trigrammes}`.
4. Noms d'hexagrammes : `{{sy:䷀ | zh:乾 | py:Qián}}` ; de trigrammes (huit trigrammes, « six enfants », tonnerre, vent…) : `{{sy:☳ | zh:震 | py:Zhèn}}` ; noms propres : `{{zh:王弼 | py:Wáng Bì}}`.
5. Titres d'ouvrages en italique : le *Liánshān* {zh:連山}. Ajouts du traducteur entre crochets [ ].
6. Caractère manquant dans le texte : `[?]` dans le pinyin et une remarque entre parenthèses à la fin de la ligne `fr:`.
7. Ne réponds que par le texte formaté, sans introduction ni conclusion.
