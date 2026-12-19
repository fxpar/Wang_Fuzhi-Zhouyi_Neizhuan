# Points à relire (traduction du 2026-12-18)

Les 53 morceaux (4b, 5a, 5b, 6a, 6b) passent `verifier.py` : chinois identique à la source, syntaxe correcte. Aucun refus. Ce qui suit vient des remarques des traducteurs (Claude Code et ses sous-agents) : à trancher avant l'import dans la liseuse.

## Caractères manquants dans la source (restitués le 2026-12-18)

Dans la source, un caractère manquant est une espace. Convention : le caractère restitué est mis entre crochets d'édition dans la ligne `zh:` (`天地〔絪〕縕`), le pinyin est complété, et la traduction porte la note « (Caractère absent de la source, restitué : {zh:絪 | py:yīn}.) ». `verifier.py` ignore le contenu des 〔 〕 quand il compare le chinois à la source, et compte les restitutions.

**44 restitués**, d'après le texte du *Yijing* cité ou le terme attendu :
- **絪** (絪縕) ×21 : 4b-01, 4b-07 ×2, 5a-05 ×3, 5a-06, 5b-03, 5b-05, 5b-07, 6a-01 ×2, 6a-05, 6a-06 ×3, 6a-09, 6a-11, 6b-06, 6b-07, 6b-09. Dans le français, {zh:縕} devient {zh:絪縕 | py:yīnyūn}.
- **悔** (après 貞) ×7 : 4b-07, 5a-01, 5b-04, 6a-01, 6a-02, 6a-09, 6a-13.
- 繻 ×3 et 禴 ×2 (4b-08) ; 隤 ×3 (6a-01) ; 纁 (6a-02) ; 餗 (6a-06) ; 虩 (5b-05) ; 庭 (5b-02) ; 馵, 輮 ×2, 蓏 (6b-10).

**4 non restitués**, marqués 〔□〕 dans le chinois et `[?]` dans le pinyin. La note dit « non restitué ». Ces caractères sont à vérifier dans une édition imprimée (*Chuanshan quanshu*, t. 1) : ctext.org refuse les accès automatisés.
- 德不〔□〕而業皆成 (5a-02) : sens attendu « faiblir ».
- 何嘗以處〔□〕享用衝 (5a-09).
- 周〔□〕之所以殺身 (5b-02) : peut-être 周顗, sans certitude.
- 無時可〔□〕 (6b-07) : sens « s'en écarter », « s'interrompre » (間 ?).

Non compté : 5a-01, « 妖妄也。 以相亂 ». L'espace y sépare une note interlinéaire du texte, il ne manque rien.

## Fautes probables du texte, gardées telles quelles

4b : 戈雪反 → 弋雪反 (4b-04, 4b-05) ; 涇 → 溼 (4b-08) ; 治 → 滯 ? (4b-09) ; 徵 → 征 ; 冷風則大和 (Zhuangzi : 泠風則小和, 4b-01) ; trigrammes intervertis dans le 彖 de 中孚 (4b-05). 王夫下 → 王天下 (6a-02) ; 伏義 → 伏羲 (6a-01, 6a-02) ; 下人 → 下入 (6a-02) ; 焉 → 為 (5a-07) ; 津歷 → 律歷 (5b-04) ; 禮 → 體 ? (5b-06) ; 地二生水 (sic, feu) et 士 → 土 (5b-03) ; 恩 → 思 (6a-05) ; 不味 → 不昧, 相人 → 相入 (6a-06) ; 書 → 晝 (6b-13) ; « 第二章 » pour le troisième (6b-05) ; ponctuations fautives (5b-07, 5b-08, 6b-02) ; 故《乾》《坤》毀… altéré (6a-02).

## Vocabulaire harmonisé (fait le 2026-12-18)

Aligné sur la partie publiée (`../français/markdown/`) ou, à défaut, sur l'usage majoritaire :
變通 « la mutation et la communication » · 錯 / 綜 « inversion / retournement » · 兩儀 (二儀) « les deux modes » · 器 « ustensile » (sauf « instrument » en 6a-05, 藏器於身) · 絪縕 « bouillonnement » · 鬼神 « les esprits et les dieux » (5a-05 garde « esprits revenants et esprits divins », glose de Wang) · 太極 « Faîte suprême ». Exception voulue : 縕 « bourre intérieure » en 5b-08 (乾坤其易之縕, autre sens).

Reste à voir : 帝 « le Souverain », 神 « le spirituel » (6b-06, 6b-07) ; neuf vertus (6a-08) : 基 fondement, 柄 manche, 本 racine, 固 fermeté, 修 culture, 裕 ampleur, 辨 discernement, 地 terrain, 制 règle ; 節 « mesure » (4b-04) ; 仇 lu « faire valoir » (4b-07, 4b-08) ; 好爵 / 靡 (4b-05).

## Lectures interprétatives (Wang contre la lecture courante)

- 德言盛，禮言恭 (5b-01) ; 危者，安其位者也 (6a-06) ; 專 lu tuán (5a-08) ; 遠 lu yuàn (6a-08) ; 豐陽已下，旅已上 (6b-14) ; 坎重艮 (6a-02).
- Polémique contre les adeptes de l'immortalité et Shao Yong (6b-04) : 陰陽交構 « union charnelle du yin et du yang ».
- Allusion attribuée à Shao Yong (vase, oreiller de porcelaine, 6a-05) : non vérifiée.

## Forme (harmonisée le 2026-12-18)

- Fins de fascicule : partout `---` puis un bloc `jing` « Fin du volume X, première / seconde partie, de la *Transmission interne du Zhouyi* » (4b-09 ajoute la note finale comme 4a.md).
- 4b suit 4a.md : `---` puis `### {{sy:… | zh:… | py:…}} {{zh:巽上巽下 | py:…}} / Nom français`, note des trigrammes, puis 彖, 象 et traits séparés par `---`.
- Marques 句 (pause de lecture) gardées dans le chinois (6a-09, 6a-13, 6b-10).

## Vérification sur l'édition gravée (2026-12-19)

Les restitutions des volumes 4b à 6b ont été vérifiées sur la gravure du *Chuanshan yishu* (scans de l'Université de Pékin sur archive.org : [02072177.cn](https://archive.org/details/02072177.cn) pour 4b, [02072178.cn](https://archive.org/details/02072178.cn) pour 5a-5b, [02072179.cn](https://archive.org/details/02072179.cn) pour 6a-6b).

- **Confirmées** : toutes les restitutions (絪 ×20 environ, 繻, 禴, 庭, 隤, 纁, 餗, 悔). Pour 悔 dans 貞悔, la gravure écrit la forme ancienne 每+卜 ; la traduction garde 悔.
- **Les 4 〔□〕 sont comblés** : 德不〔斁〕 (5a-02, probable), 處〔錞〕用衝 (5a-09 : la source avait coupé 錞 en un blanc + 享 ; correction déclarée dans `outils/verifier.py`), 周〔顗〕 (5b-02), 無時可〔戮〕 (6b-07, sens à relire).
- **Corrigé** : 〔虩虩〕 et non 〔虩〕 (5b-05).
- **Non vérifiables** : 絪, 馵, 輮 ×2, 蓏 en 6b (fin du chapitre 11 du *Shuōguà*) : les demi-feuilles 14b à 16a manquent dans le scan.
- **Différences de texte signalées** : la gravure a 隤與穨同 (la source : 頹), 交相入 (6a ; la source : 交相人, sans doute fautif), 何嘗以處錞用沖 (沖 pour 衝), 上元法天 (元 pour 玄, tabou Kangxi).
