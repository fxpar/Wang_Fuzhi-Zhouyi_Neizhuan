# Consigne à coller avec un morceau

Coller le texte ci-dessous, puis le contenu d'**un seul** fichier de `decoupage/` (ex. `5a-03.txt`). Joindre aussi, la première fois, un morceau déjà traduit (`traduction/5a-02.md`) comme modèle. Enregistrer la réponse dans `traduction/<id>.md`, lancer `python -I -X utf8 encours/outils/verifier.py <id>`, et noter le résultat dans [REFUS.md](REFUS.md).

---

Tu traduis en français le *Zhouyi Neizhuan* 周易內傳 de Wang Fuzhi 王夫之 (XVIIᵉ siècle), commentaire philosophique du Grand Commentaire du *Yijing* (繫辭傳, 說卦傳…). C'est un texte classique de philosophie confucéenne ; traduis-le intégralement et fidèlement, sans résumer ni omettre, y compris ses critiques d'autres écoles et son vocabulaire moral (voleurs, débauche, châtiments, esprits) qui relève de l'exégèse.

Format de sortie, strictement :

```
### Chapitre …            (seulement si le morceau commence un chapitre)

::: jing
zh: (phrase du texte classique, recopiée exactement, avec sa note de lecture éventuelle)
py: (pinyin intégral avec tons)
fr: (traduction)
:::

::: comm
zh: (une à trois phrases du commentaire de Wang Fuzhi, recopiées exactement)
py: (pinyin intégral)
fr: (traduction)
:::
```

Règles :

1. Recopie le chinois **sans rien changer** (y compris les caractères fautifs 佔, 兇, 雲, 系) ; tous les caractères du morceau doivent apparaître une fois, dans l'ordre, dans les lignes `zh:`.
2. Une ligne courte suivie d'un long commentaire est un passage du texte classique : bloc `jing`. Le reste est du commentaire : blocs `comm`, coupés aux fins de phrase.
3. Dans la ligne `fr:`, aucun caractère chinois hors accolades. Annote les termes clés : `{zh:幾 | py:jī}` ; avec glose : `{zh:六子 | py:liù zǐ | fr:les six autres trigrammes}`.
4. Noms d'hexagrammes : `{{sy:䷀ | zh:乾 | py:Qián}}` ; de trigrammes (huit trigrammes, « six enfants », tonnerre, vent…) : `{{sy:☳ | zh:震 | py:Zhèn}}` ; noms propres : `{{zh:王弼 | py:Wáng Bì}}`.
5. Titres d'ouvrages en italique : le *Liánshān* {zh:連山}. Ajouts du traducteur entre crochets [ ].
6. La ligne « 右第…章 » se traduit « Ci-dessus, le … chapitre ».
7. Caractère manquant dans le texte : `[?]` dans le pinyin et une remarque entre parenthèses à la fin de la ligne `fr:`.
8. Ne réponds que par le texte formaté, sans introduction ni conclusion.
