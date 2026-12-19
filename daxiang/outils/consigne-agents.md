# Consigne commune aux agents de traduction (Daxiang jie)

Racine : `C:\Users\fxp33\PortableApps\UwAmp\www\Wang_Fuzhi-Zhouyi_Neizhuan\daxiang` (dossier `daxiang/` du dépôt).

Œuvre : *Zhouyi Daxiang jie* 周易大象解 de Wang Fuzhi, « Explication de la Grande Image du Zhouyi » : pour chacun des 64 hexagrammes, la phrase du *Grand Image* (大象, « 君子以… ») puis le commentaire de Wang Fuzhi. Texte en caractères simplifiés.

## À lire d'abord
- `../outils/SYNTAXE.md` : la syntaxe Markdown du dépôt (blocs `::: jing` / `::: comm` / `::: note`, lignes `zh:` / `py:` / `fr:`, annotations `{zh:… | py:…}` et termes `{{sy:… | zh:… | py:…}}`).
- `../waizhuan/traduction/1-01.md` : morceau modèle d'une œuvre voisine du même auteur, validé. Imiter son ton, son découpage en blocs (1 à 3 phrases par bloc `comm`), ses annotations, son pinyin intégral avec tons.
- `outils/hexagrammes.tsv` : symbole, nom (simplifié), pinyin, nom français de chaque hexagramme.

## Format de chaque hexagramme
La source donne, pour chaque hexagramme : une ligne titre « 乾　 　 乾上乾下 » (nom, puis composition), la phrase du Grand Image, puis un ou plusieurs paragraphes de commentaire. Écrire exactement :

```
---

### {{sy:䷀ | zh:乾 | py:Qián}} / L'Élan créateur (Le Ciel)

::: note
zh: 乾上乾下
py: Qián shàng Qián xià
fr: {{sy:☰ | zh:乾 | py:Qián}} en haut, {{sy:☰ | zh:乾 | py:Qián}} en bas.
:::

::: jing
zh: 天行健，君子以自强不息。
py: Tiān xíng jiàn, jūnzǐ yǐ zìqiáng bù xī.
fr: Le Ciel se meut avec vigueur ; l'homme de bien, en conséquence {zh:以 | py:yǐ}, se fortifie lui-même sans relâche.
:::

::: comm
zh: …
py: …
fr: …
:::
```

- Garder l'ordre de la source dans la ligne de composition (« 坤下坤上 » reste dans cet ordre) ; trigrammes avec leur symbole : ☰ 乾, ☷ 坤, ☳ 震, ☵ 坎, ☶ 艮, ☴ 巽, ☲ 离, ☱ 兑.
- Titre d'hexagramme exactement comme dans `hexagrammes.tsv`, précédé de `---`.
- Morceau 01 : commence par `## {{zh:卷一·六十四卦大象 | py:Juàn yī · liùshísì guà dà xiàng}} Volume un · La Grande Image des soixante-quatre hexagrammes` (puis `---` avant le premier `###`).
- Morceau 00 (préface) : `# {{zh:周易大象解 | py:Zhōuyì Dàxiàng jiě}}`, un bloc `::: note` (`fr: Zhōuyì Dàxiàng jiě` puis `fr: Explication de la Grande Image du Zhouyi`), `---`, `### {{zh:序 | py:Xù}} Préface`, puis les blocs `comm` ; la signature « 衡阳王夫之序。 » dans un dernier bloc `comm`.
- Morceau 08 : la dernière ligne « 《周易大象解》全书终 » : `---` puis un bloc `::: jing` avec `zh:`, `py:` et `fr: Fin de l'*Explication de la Grande Image du Zhouyi*.`
- 大象 = la Grande Image ; 象 seul = l'image ; 彖 *Tuàn* ; 爻 les traits.

## Travail
Pour chaque morceau `decoupage/<id>.txt` qui t'est confié : écris `traduction/<id>.md`, puis lance
`python -I -X utf8 outils/verifier.py <id>` (depuis `daxiang/`) et corrige jusqu'à obtenir `chinois_identique=True` et 0 partout. Ne touche à aucun autre fichier.

## Vocabulaire commun (à respecter)
道 la Voie · 德 la vertu · 太极 le Faîte suprême · 器 ustensile · 圣人 le saint · 君子 l'homme de bien · 小人 l'homme de peu · 先王 les rois d'autrefois · 后 le souverain · 理 principe (天理 principe céleste) · 气 souffle · 性 nature · 情 dispositions · 才/材 capacités / matériaux · 象 image · 数 nombre · 几 germe · 诚 sincérité · 仁 humanité · 义 justice · 礼 rites · 智 sagacité · 信 fiabilité · 吉凶 faste / néfaste · 悔吝 regret et gêne · 时 le moment · 位 la place · 释氏 / 释 les bouddhistes · 老氏 Lǎozǐ · 庄、列 Zhuāngzǐ et Lièzǐ · 异端 les doctrines hétérodoxes · 阴阳 yin et yang (sans annotation).
Annotations en caractères simplifiés, comme la source.

## Signalements (dans ton rapport final, pas dans les fichiers)
Traduire intégralement, sans refus ni coupure. Rapport court : caractère manquant (espace au milieu du chinois : la garder, `[?]` dans le pinyin, remarque en fin de `fr:`), faute probable du texte, lecture douteuse. Cite au plus quelques caractères. Termine par la liste des morceaux et le résultat du vérificateur.
