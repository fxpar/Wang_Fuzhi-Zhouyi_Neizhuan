# Consigne : traiter les blancs du *Zhouyi baishu* d'après l'édition du *Siku quanshu*

Racine : `baishu/`. Les traductions `traduction/<id>.md` sont faites et passent le vérificateur. Chaque blanc de la source (une espace au milieu du chinois) y est gardé dans `zh:`, avec `[?]` dans le pinyin et une remarque dans `fr:`.
L'édition du *Siku quanshu* (Wikisource) a été alignée sur ces blancs : `outils/blancs-siku.tsv`. Les décisions ci-dessous sont arrêtées : applique-les, sans en ajouter.

## Trois cas
1. **Séparateur** (pas de caractère manquant) : supprimer l'espace dans `zh:` (ou la laisser si elle sépare deux parties d'un titre), supprimer le `[?]` correspondant du pinyin et la remarque « caractère manquant » de `fr:`. Si la traduction avait inventé un mot pour ce blanc, l'enlever.
2. **Restitué** : remplacer l'espace par `〔X〕` dans `zh:` (et dans le titre `###` si c'est le lemme), remplacer `[?]` par la lecture donnée, traduire en conséquence, et remplacer la remarque par : « 〔X〕 : absent de la source, restitué d'après l'édition du *Siku quanshu* » (`X` dans une annotation `{zh:X | py:…}`), plus la précision donnée ci-dessous s'il y en a une.
3. **Laissé en blanc** : garder l'espace et `[?]` ; la remarque devient « caractère manquant, en blanc aussi dans l'édition du *Siku quanshu* », suivie de la conjecture déjà présente s'il y en a une.

## Décisions, morceau par morceau (contexte : voir `outils/blancs-siku.tsv`)
- 1-01, « 鸟兽亦然。 生则 » : séparateur.
- 1-03, « 伦愈 矣 » : 〔斁〕 dù.
- 1-03, lemme « 匪其彭 晢 » : 〔明〕 míng (titre et toute reprise).
- 1-04, « 受殷 钺 » : 〔鈇〕 fū. « 其字从 音愆 » : 〔䇂〕 qiān. « 音愆 辠之 » : séparateur. « 辠之 ，又为 » : 〔䇂〕 qiān. « 故其 诞 » : 〔誖〕 bèi. Lemme « 先甲后甲　 先庚后庚附 » : séparateur de titre (laisser l'espace, pas de remarque).
- 1-06, « 正月中。 而后 » et « 桌子。 其爵 » : séparateurs.
- 1-07, « 音嗣 者 » : séparateur.
- 2-01, lemme « 愁如　王母 » : séparateur de titre. « 《春秋传》“ 出出” » : 〔譆譆〕 xī xī (précision : le Siku, corrompu, a « 譆譆譆譆 » ; leçon du *Zuozhuan*, duc Xiang 30). « 出出”， 乘 » : séparateur. « 赙襚归 之益 » : 〔餫〕 yùn.
- 2-02, les quatre blancs du lemme 陆夬夬 (« 皆以 陆 », « 邱光庭以 为 », « 按 字当从卝 », « 故曰陆。 、苋字相近 ») : 〔萈〕 huán. Ajouter aussi 〔萈〕 en tête du lemme (`{{zh:〔萈〕陆夬夬 | …}}`). Précision : « le Siku normalise en 莧 ; le texte lui-même (萈、苋字相近, composant 卝) montre qu'il s'agit de 萈 ».
- 2-03, « 受 钺 » : 〔鈇〕 fū.
- 3-01, « 知去声 者 » et « 彼尔维何”。 绵 » : séparateurs (la conjecture 镾 est à retirer).
- 3-02, « 天一地二 至 所以 » (deux espaces du lemme) : séparateurs de titre.
- 3-03, « 有六　 一段 » et « 乎盈。” 少阴 » : séparateurs. « “错”者， 金 » : 〔鑢〕 lǜ.
- 3-05, « 脱于 尾 » : 〔赬〕 chēng (« la queue rouge [du poisson épuisé] », *Shijing*, « 鲂鱼赬尾 »).
- 4-01, « 非。 凡 » et « 起数。 卦画 » : séparateurs.
- 4-02, « 雷以动之　 以下八章 » et « 大过颠也　 以下八卦 » : séparateurs de titre.
- 5-01 : « 班作 ， » : 〔驙〕 zhān (le Siku : « 说文班当作驙 »). « 泣涕 如 » et « 如”。 ，力延反 » : 〔㦁〕 lián (les deux). « 胏 … 作 ，从肉从仕 » : en blanc aussi. « 作“ 于地” » et « 于地”。 ，吕支反 » : 〔䕻〕 lí (les deux). « “昃”正作“ ” » : en blanc aussi. « 一本作 ，亦非 » : 〔𣅳〕. « “日 乃克葬” » : 〔昃〕 zè (précision : « le Siku porte 昊, faute ; le *Chunqiu* a 日下昃乃克葬 »). « 音 ，与此不同 » : en blanc aussi.
- 5-02 : « “允”作“ ” » : en blanc aussi. Les trois blancs autour de 槷 (« 于槷 ” », « 鱼祭反。 ，五结反 », « 相摩也。 ，徐锴 ») : 〔𦤙〕 niè. « “血”作“ ” » : 〔𥁃〕 huāng (précision : « variante de 衁 »). « “ 其屋” » : 〔寷〕 fēng. « ‘斯’当作‘ ’ » et « ’。 ，贱人也 » : 〔㒋〕 sī (les deux). « 卦名当作“ ” », « 上从 ， 亦具也 » (deux blancs), « 荐之， 顺之义 » : en blanc aussi.
- 5-03 : « 作“ 然” » et « 然”。 、胡沃反 » : 〔寉〕 hè (les deux). « 作“ 牛” » et « 牛”。 ，平秘反 » : 〔犕〕 bèi (les deux). Lemme « 天地 缊 » : 〔絪〕 yīn. « 天地壹 ” » et « 壹 ，交而不泄 » : 〔㚃〕 yūn (les deux). « 读如字。 ，音于因反 » : 〔㚃〕 yūn. « 今用“ 席” » : 〔絪〕 yīn. « 熯作 ， » : en blanc aussi.

## Contrôle
Après chaque fichier : `python -I -X utf8 outils/verifier.py <id>` depuis `baishu/` (les 〔 〕 sont ignorés dans la comparaison) ; exiger `chinois_identique=True` et 0 partout. Aucun `[?]` ne doit rester ailleurs qu'aux blancs « en blanc aussi ». Ne touche qu'aux fichiers de `traduction/` qui te sont confiés.
