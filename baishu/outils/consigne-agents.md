# Consigne commune aux agents de traduction (Zhouyi baishu)

Racine : `C:\Users\fxp33\PortableApps\UwAmp\www\Wang_Fuzhi-Zhouyi_Neizhuan\baishu` (dossier `baishu/` du dépôt).

Œuvre : *Zhouyi baishu* 周易稗疏 de Wang Fuzhi, « Notes éparses sur le Zhouyi » : notes philologiques et concrètes (objets, rites, lieux, mots, astronomie) sur des expressions du *Yijing*, suivies du *Zhouyi kaoyi* 周易考异 (« Examen des variantes du Zhouyi », relevé des leçons différentes du texte). Texte en caractères simplifiés, ponctué (édition 标点本 de diancang.xyz). Le morceau 0-01 est la notice 提要 rédigée par les éditeurs du *Siku quanshu* (XVIIIe s.), pas par Wang Fuzhi.

## À lire d'abord
- `../outils/SYNTAXE.md` : la syntaxe Markdown du dépôt (blocs `::: jing` / `::: comm` / `::: note`, lignes `zh:` / `py:` / `fr:`, annotations `{zh:… | py:…}` et termes `{{sy:… | zh:… | py:…}}`).
- `../daxiang/traduction/01.md` : morceau modèle d'une œuvre du même auteur, validé. Imiter son ton, son découpage en blocs (1 à 3 phrases par bloc `comm`), ses annotations, son pinyin intégral avec tons.
- `outils/hexagrammes.tsv` : symbole, nom (simplifié), pinyin, nom français de chaque hexagramme.

## Structure de la source
Chaque section commence par un paragraphe court sans ponctuation : le lemme, c'est-à-dire l'expression du *Yijing* commentée (« 括囊 », « 或跃在渊 », parfois un simple nom d'hexagramme « 乾 », « 蒙 »). Suivent un ou plusieurs paragraphes de note.

## Format
- Titre de volume (première ligne de 1-01, 2-01, 3-01, 4-01, et « 周易考异 » en 5-01) :
  ```
  # {{zh:周易稗疏卷一·上经 | py:Zhōuyì bàishū juǎn yī · shàng jīng}}

  ::: note
  fr: Zhōuyì bàishū juǎn yī · shàng jīng
  fr: Notes éparses sur le Zhouyi, volume un · Canon supérieur
  :::
  ```
  (Volume deux · Canon inférieur ; volume trois · Grand Commentaire, section supérieure ; volume quatre · Explication des trigrammes ; pour 5-01 : `# {{zh:周易考异 | py:Zhōuyì kǎoyì}}` et « Examen des variantes du Zhouyi ».) Pour 0-01 : `# {{zh:提要 | py:Tíyào}}` et la note « Notice des éditeurs du *Siku quanshu* ».
- Chaque lemme : `---` puis un titre `###` :
  - lemme = nom d'hexagramme seul : `### {{sy:䷀ | zh:乾 | py:Qián}} / L'Élan créateur (Le Ciel)` (exactement comme `hexagrammes.tsv`) ;
  - autre lemme : `### {{zh:括囊 | py:kuò náng}} « Lier le sac »` (traduction française entre guillemets). Si le lemme contient une espace et une précision (« 先甲后甲　 先庚后庚附 », « 雷以动之　 以下八章 »), tout le chinois va dans `zh:` tel quel, la précision est traduite : `### {{zh:先甲后甲　 先庚后庚附 | py:xiān jiǎ hòu jiǎ, xiān gēng hòu gēng fù}} « Avant jiǎ, après jiǎ » (avec « avant gēng, après gēng »)`.
- Puis les paragraphes de note en blocs `::: comm` (zh/py/fr).
- « 《周易稗疏》卷一终 » (et « 全书终 ») : `---` puis un bloc `::: jing` avec `zh:`, `py:` et `fr: Fin du volume un des *Notes éparses sur le Zhouyi*.`
- Un morceau qui commence au milieu d'un volume n'a pas de titre de volume : il commence par `---` et le titre `###` de son premier lemme.
- Les citations du *Yijing* et d'autres classiques : traduire, et annoter les termes importants. Les explications de caractères (« 乾之为字，从倝从乙 ») : garder les caractères analysés en annotation `{zh:倝 | py:gàn}` dans la ligne fr, jamais de chinois nu. Les indications de prononciation (« 音愆 », « 锄侯反 », fanqie) : traduire (« se prononce comme 愆 », « lecture chú + hóu ») avec annotations.
- *Kaoyi* (morceaux 5-xx) : les lemmes sont des expressions du *Yijing*, les notes donnent des variantes (« 《说文》作… »). Rendre « 作 » par « écrit… » ; garder chaque variante en annotation `{zh:… | py:…}`.

## Caractères manquants
La source a des blancs (une espace au milieu du chinois) là où un caractère rare n'a pas été transcrit. Garder l'espace dans `zh:`, `[?]` dans le pinyin, remarque en fin de `fr:` (« caractère manquant dans la source »), avec une conjecture si le contexte l'impose. Ne jamais ajouter de caractère dans `zh:`.

## Travail
Pour chaque morceau `decoupage/<id>.txt` qui t'est confié : écris `traduction/<id>.md`, puis lance
`python -I -X utf8 outils/verifier.py <id>` (depuis `baishu/`) et corrige jusqu'à obtenir `chinois_identique=True` et 0 partout. Ne touche à aucun autre fichier.

## Vocabulaire commun (à respecter)
道 la Voie · 德 la vertu · 圣人 le saint · 君子 l'homme de bien · 小人 l'homme de peu · 先王 les rois d'autrefois · 理 principe · 气 souffle · 性 nature · 象 image · 数 nombre · 爻 trait · 彖 *Tuàn* · 象传 *Xiàng* · 系辞 Grand Commentaire · 说卦 Explication des trigrammes · 本义 le *Benyi* (de Zhu Xi) · 程传 le commentaire de Cheng Yi · 旧说 / 旧释 l'ancienne explication · 吉凶 faste / néfaste · 悔吝 regret et gêne · 无咎 sans faute · 阴阳 yin et yang (sans annotation).
Annotations en caractères simplifiés, comme la source.

## Signalements (dans ton rapport final, pas dans les fichiers)
Traduire intégralement, sans refus ni coupure. Rapport court : caractères manquants (avec conjecture), fautes probables du texte, lectures douteuses. Cite au plus quelques caractères. Termine par la liste des morceaux et le résultat du vérificateur.
