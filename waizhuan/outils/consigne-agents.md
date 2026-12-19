# Consigne commune aux agents de traduction (Waizhuan)

Racine : `C:\Users\fxp33\PortableApps\UwAmp\www\Wang_Fuzhi-Zhouyi_Neizhuan\waizhuan` (dossier `waizhuan/` du dépôt).

## À lire d'abord
- `CONSIGNE-IA.md` : format et règles (à suivre strictement).
- `traduction/1-01.md` : morceau modèle, validé. Imiter son ton, son découpage en blocs (1 à 3 phrases), ses annotations, son pinyin intégral avec tons.
- `outils/hexagrammes.tsv` : symbole, nom (simplifié), pinyin, nom français de chaque hexagramme. Titre d'hexagramme exactement : `### {{sy:䷀ | zh:乾 | py:Qián}} / L'Élan créateur (Le Ciel)`.

## Travail
Pour chaque morceau `decoupage/<id>.txt` qui t'est confié : écris `traduction/<id>.md`, puis lance
`python -I -X utf8 outils/verifier.py <id>` (depuis `waizhuan/`) et corrige jusqu'à obtenir `chinois_identique=True` et 0 partout. Ne touche à aucun autre fichier (ni PLAN, ni REFUS, ni les morceaux des autres).

## Titres
- Premier morceau d'un volume : `# {{zh:周易外传卷二 | py:Zhōuyì Wàizhuàn juǎn èr}}` puis un bloc `::: note` (pinyin du titre, puis « Transmission externe du Zhouyi, volume deux »), puis `---`.
- Mettre une ligne `---` avant chaque titre `###` (hexagramme, chapitre, traité), sauf s'il suit directement le `---` du titre de volume.
- Sous-parties : `#### {{zh:二 | py:èr}} · 2`.
- Volumes 5-6 : `### {{zh:第二章 | py:dì èr zhāng}} Deuxième chapitre`. Le premier chapitre n'a pas de titre chinois dans la source : mettre `### Premier chapitre` (sans chinois) avant sa première sous-partie.
- Volume 7 : `### {{zh:说卦传 | py:Shuōguà zhuàn}} Explication des trigrammes`, `### {{zh:序卦传 | py:Xùguà zhuàn}} Séquence des hexagrammes`, `### {{zh:杂卦传 | py:Záguà zhuàn}} Hexagrammes mêlés`.
- Un morceau qui commence au milieu d'une section n'a pas de titre (sauf ceux de sa source).
- « 《周易外传》卷X终 » (et « 全书终 ») : `---` puis bloc `::: jing` : `fr: Fin du volume X de la *Transmission externe du Zhouyi*.`

## Vocabulaire commun (à respecter)
道 la Voie · 德 la vertu · 太极 le Faîte suprême · 两仪 les deux modes · 器 ustensile (形器 les formes et les ustensiles) · 絪缊 bouillonnement · 变通 la mutation et la communication · 错 / 综 inversion / retournement · 鬼神 les esprits et les dieux · 圣人 le saint · 君子 l'homme de bien · 小人 l'homme de peu · 理 principe (天理 principe céleste) · 气 souffle · 性 nature · 情 dispositions · 才/材 capacités / matériaux · 象 image · 数 nombre · 几 germe · 诚 sincérité · 仁 humanité · 义 justice · 礼 rites · 智 sagacité · 信 fiabilité · 元亨利贞 origine, développement, profit, rectitude · 吉凶 faste / néfaste · 悔吝 regret et gêne · 贞 / 悔 trigramme intérieur / extérieur · 彖 *Tuàn* · 象传 *Xiàng* · 文言 *Wényán* · 系辞 Grand Commentaire · 释氏 les bouddhistes · 老氏 Lǎozǐ · 生生 la vie qui engendre la vie · 阴阳 yin et yang (sans annotation).
Annotations en caractères simplifiés, comme la source.

## Signalements (dans ton rapport final, pas dans les fichiers)
Rapport court, par morceau seulement s'il y a quelque chose : refus ou hésitation du modèle (il ne doit pas y en avoir : traduire intégralement), caractère manquant (espace au milieu du chinois : la garder, `[?]` dans le pinyin, remarque en fin de `fr:`), faute probable du texte, lecture douteuse. Cite au plus quelques caractères, jamais de longs passages chinois. Termine par la liste des morceaux et le résultat du vérificateur.
