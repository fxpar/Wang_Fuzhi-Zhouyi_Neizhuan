# 3b : ䷪ 夬 Guài (doublon) et ䷯ 井 Jǐng (refus DeepSeek, double passe Gemini)

Fichier : `français/markdown/3b.md` (chinois : `original/3b.txt`). Scripts : `scratchpad/jullien/scripts/` (`jing_data.py` = texte reconstruit de Jing, `py_build.py` = pinyin, `appliquer.py` = remplacement avec assertions, `controle_zone.py`).

## 1. ䷪ 夬 Guài

### Inventaire (numéros de ligne avant correction)

| Lignes | Version | Chinois couvert | État |
|---|---|---|---|
| 1252-1316 | texte principal (comm zh/py/fr) | 《夬》之為決者 … 二者皆危道也 ; 嗚呼 … 得失也 | complet, **mais saute** 故統帥群陽以擯一陰… |
| 1318-1321 | texte principal | 故三代以下 … 千古同悲 | zh complet, **py tronqué, pas de fr** |
| 1325-1374 | `+++ variante Doublon`, deux titres « ### CENSURE » | 4 notes fr seules (résumé de 1252-1285 : 《夬》之為決者 … 必矣) ; comm 以義制利 … 危道也 (doublon) ; **comm 故統帥群陽…** (seule version) ; comm 嗚呼 … 得失也 (doublon) ; comm 故三代以下 (zh complet, py tronqué, pas de fr) | |
| 1376-1378 | note fr seule, hors variante | traduction résumée de 故三代以下 … | sans zh |

Le passage sur les barbares (處夷狄者，抑之使下而撫之 …) était complet dans le texte principal (l. 1283-1285, déjà corrigé : « les garde à l'intérieur et les tient sous clôture ») ; la variante n'en donnait qu'un résumé (« on les place à l'intérieur et on les contient »). Ce qui manquait vraiment, c'est la suite sur les barbares : **故三代以下，為王者不治夷狄之說…** (cité par Jullien), sans traduction nulle part sauf la note résumée de la l. 1376.

### Retenu
- Texte principal 1252-1316, inchangé (deux corrections de pinyin : 閒 *xián* et non *jiàn* l. 1284, 間 *jiàn* l. 1302).
- De la variante : le seul bloc absent du texte principal, **故統帥群陽以擯一陰，而且進且退，終窒礙而不得坦然以自信焉** (zh/py/fr), inséré à sa place, entre 二者皆危道也 et 嗚呼.
- Rejeté : les notes résumées, les doublons, les titres « CENSURE », la zone `+++ variante`, la note 1376 et les `---` parasites.

### Traduit par moi
> 故三代以下，為王者不治夷狄之說，自以為道勝無憂，而永嘉、靖康，憑陵禍發，垂至於祥興海上之慘，千古同悲。

« C'est pourquoi, après les Trois Dynasties, on a professé la doctrine selon laquelle "le roi ne gouverne pas les barbares", en se croyant sans rien à craindre puisque la Voie l'emportait ; et ce furent Yongjia et Jingkang, où l'invasion fit éclater le malheur [chute de Luoyang en 311, de Kaifeng en 1127], et l'on en vint jusqu'au désastre sur la mer de l'ère Xiangxing [fin des Song à Yamen, en 1279] : mille générations en partagent la même affliction. » (avec zh, py complet et annotations)

Au passage, dans la zone : l. 1631 « Zhou [Yi 周顗] » avait un caractère nu dans le fr (signalé par `controle.py`), mis en annotation.

## 2. ䷯ 井 Jǐng

### Inventaire (numéros de ligne avant correction)

| Lignes | Version | Couvre | Défauts |
|---|---|---|---|
| 3904 | DeepSeek | rien (« ### CENSURÉ ») | |
| 3914-4161 | Gemini, passe 1 | jugement ; 《井》《革》《鼎》… (en note, sans zh) ; 《井》之為井 … 陰象田畝 ; Tuan et ses 3 citations + comm ; les 6 traits et leurs Xiang avec comm | titres parasites (« Zhouyi Neizhuan - Volume 3… », « Traduction littérale : ») ; textes du *Yijing* en `note` ; comm des traits **sans ligne zh** ; **manquent** : la fin du grand commentaire (上四爻一陽一陰 … 存乎其人爾, ≈ 1/3 du paragraphe), tout le commentaire 改邑不改井 … 大辨昭然矣, le 《象》曰：木上有水 et son commentaire |
| 4162-fin | Gemini, passe 2 « Analyse détaillée… (Suite) » | redouble la passe 1 : 《井》之為井 … 準式 ; début seulement de 改邑不改井 … 無能堙塞也 ; traits 1-6 | tout en `note` avec « Traduction littérale : » ; 初六 Xiang tronqué au milieu ; « Note de Wang Fuzhi » inventée ; mêmes lacunes |

### Ce que j'ai fait
Reconstruction complète au format des autres hexagrammes de 3b (titre conservé, note Symbole, blocs `jing` / `comm` avec `zh:` copié de `original/`, `py:`, `fr:`) : 18 blocs `jing` et 60 blocs `comm`, dans l'ordre du chinois, avec des séparateurs `---` aux grandes articulations, note de fin.

- **Repris des versions Gemini (revus) :** le sens de la passe 1 pour les passages qu'elle couvre (plus complète et plus littérale que la passe 2), réécrit pour suivre le glossaire (homme noble / homme de peu, ustensile, substance, disposition…) et l'usage des blocs `jing` de 3b (néfaste, pas de faute, sincérité, excellent présage, « Six à la première place »…).
- **Traduit par moi intégralement :** 上四爻一陽一陰 … 有井邑之象焉 ; 邑雖殊 … 釋者未易通焉 ; 約而言之 … 不為功於人物 ; 則數義相通 … 存乎其人爾 ; tout le commentaire du jugement 改邑不改井 … 大辨昭然矣 (sauf la 1re phrase, revue sur la passe 2) ; 《象》曰：木上有水，井，君子以勞民勸相 et son commentaire (“相”，助也 … 則為小人) ; tous les `zh` et `py` des blocs de commentaire.
- **Contresens corrigés au passage :** 九二 Xiang 無為塞其下流之防，而汲之以上，則必竭 (Gemini : « si l'on ne puise pas… » ; lu : « personne ne dresse de digue… ni ne la puise… : elle tarit », ce qui explique 無與) ; 上六 善之長 (Gemini : « croissance du bien » ; c'est la glose de 元 du *Wenyan*, « le chef du bien ») ; 六行 *xíng* (et non *háng*) ; 作人之所以需壽考 (allusion à l'ode 棫樸 : former les hommes demande une longue vie) ; 收 « montants du treuil » (glose de Wang Fuzhi, *shòu* selon le fanqie, Gemini : « achevé ») ; 汔至 « arrivé jusqu'au fond » (glose 至其底也) ; 往來井井 lu selon Wang Fuzhi (puits alignés, « aller » = traits 3-6 tournés vers l'extérieur, « venir » = traits 1-2).
- 邑 est rendu « bourg » partout (jing et comm), parce que Wang Fuzhi en fait l'unité fiscale de quatre puits (四井為邑) et en tire le sens de 改邑不改井 ; les versions Gemini disaient « cité ».

### Doutes
- **繘** : absent de la source (blanc dans 未 井, deux fois) ; restitué `未〔繘〕井` dans les lignes zh, avec la note « (Caractère absent de la source, restitué : …) » comme en 4b. Lu *yù* ; certaines éditions donnent *jú*. Non vérifié sur l'édition gravée.
- **Pinyin** : écrit à partir de `donnees/pinyin.json` avec une table de corrections des polyphones (為, 興, 長轂, 一乘, 廬舍, 上水 *shǎng* selon le fanqie, 井泥 *nì*, 收 *shòu*, 哲相 *xiàng*, 定分 *fèn*…), relu ligne à ligne mais pas syllabe par syllabe. 射 laissé *shè* (fanqie 食亦反). Le journal du projet dit que le pinyin n'avait jamais été généré : celui-ci l'a été en partie, puis corrigé.
- 迭賦 (« la contribution répartie à tour de rôle des 72 fantassins ») et 塍埒 « levées et talus » : sens technique incertain.
- Dans 汲引之若將不及 et 害且至而不足以興利久矣, j'ai suivi le sens général ; 久矣 rendu « durable ».

## Contrôles
- 井 : les 2 409 caractères de `original/3b.txt` (l. 549-625) sont dans les lignes zh, dans l'ordre, identiques (〔繘〕 retiré).
- 夬 : identiques sauf 4 écarts antérieurs à mon travail, hors des lignes touchées (restitutions de 頄 et un 後/反 dans un fanqie de 九二).
- Blocs fermés ; accolades et « » équilibrés ; plus de titre parasite, de « CENSURE » ni de `variante` dans les deux zones.
- `outils/controle.py` sur 3b : 0 ligne mal formée, 0 fr avec chinois nu, 0 accolade déséquilibrée.
- `git diff` de 3b : seules les zones 夬 (≈ 1284-1380 d'avant) et 井 (3898-fin) changent. (00, 1b, 4a ont des modifications d'autres agents, non touchées.) Rien n'est commité.
