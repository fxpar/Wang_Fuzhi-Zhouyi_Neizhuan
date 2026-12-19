# Consigne : écarts entre notre traduction du *Zhouyi Neizhuan* et François Jullien

But : un état des lieux des écarts entre **notre traduction française** du *Zhouyi Neizhuan* 周易內傳 de Wang Fuzhi et **la traduction qu'en donne François Jullien** dans *Figures de l'immanence* (Grasset, 1993). Lecture seule : ne modifie AUCUN fichier du projet. Tu écris seulement ton fichier de sortie.

## Les sources

- **Jullien** : le texte de ton chapitre (fichier indiqué dans ta mission). Jullien cite Wang Fuzhi entre guillemets « … » ou le paraphrase, avec un renvoi de page à *Chuanshan quanshu*, Yuelu shushe, Changsha, 1988, vol. I : « (p. 550) », « (cf. WFZ, p. 550) », « (A, § 9 ; cf. WFZ, p. 550) ». A = Grand commentaire (Xici) partie 1, B = partie 2. Il donne souvent un terme en pinyin Wade/pinyin entre parenthèses, suivi d'une lettre renvoyant au glossaire (ex. « latent » (you)(a)). Les citations de Philastre / Wilhelm / Legge (§ …) concernent le texte canonique du *Yijing*, pas Wang Fuzhi : ne les relève que si Jullien en donne sa propre traduction et qu'elle diffère nettement de la nôtre (bloc `jing`).
- **Notre traduction** : `C:\Users\fxp33\PortableApps\UwAmp\www\Wang_Fuzhi-Zhouyi_Neizhuan\français\markdown\*.md`. Format : blocs `::: comm` (commentaire de Wang Fuzhi) ou `::: jing` (texte canonique), avec une ligne `zh:` (chinois traditionnel) puis `fr:` (traduction) ; les termes sont annotés `{zh:… | py:…}`. Découpage :
  - 00.md : 周易內傳發例 (principes) — dans Yuelu 1988 vers p. 649 et suivantes
  - 1a : Qian, Kun · 1b : Zhun → Pi · 2a : Tongren → Guan · 2b : Shike → Li (dont Bo, Fu) · 3a : Xian → Xie (dont Heng) · 3b : Sun → Jing (dont Yi, Guai, Gou) · 4a : Ge → Lü · 4b : Xun → Weiji (dont Jiji, Weiji)
  - 5a : Xici A ch. 1-7 · 5b : Xici A ch. 8-12 · 6a : Xici B · 6b : Shuogua, Xugua, Zagua
  - Repères approximatifs Yuelu 1988 (à vérifier par le contenu) : Qian commence p. 41 ; Xici A ≈ p. 503-570 ; Xici B ≈ p. 570-612.
  - Les fichiers sont gros : cherche avec Grep (sur le chinois probable ou sur des mots français) plutôt que de tout lire.
- Pour retrouver le chinois d'une citation de Jullien : déduis-le du contexte (hexagramme, paragraphe du Xici, pinyin donné par Jullien), puis Grep dans le `.md` concerné (caractères traditionnels) ; au besoin le chinois brut est aussi dans `original\*.txt`.

## Ce que tu relèves

Pour CHAQUE citation ou paraphrase serrée de Wang Fuzhi chez Jullien (renvoi de page à l'appui ou évidente), retrouve le passage chinois et notre traduction, et compare. Classe l'écart :

- **sens** : les deux traductions ne disent pas la même chose (contresens possible d'un côté ou de l'autre) — dis lequel te paraît le plus juste au regard du chinois, et pourquoi, en une ou deux phrases ;
- **terme** : même sens global mais un concept clé rendu différemment (ex. 幾 « amorce » chez Jullien vs « germe » chez nous ; 誠, 理, 神, 化, 變, 通, 道, 器, 幽/明, 隱/顯, 健/順, 體/用…) — c'est le plus important pour nous : la cohérence terminologique ;
- **omission / ajout** : un membre de phrase présent chez l'un, absent chez l'autre ;
- **forme** : seulement le style (ne les liste pas une à une : compte-les et donne un ou deux exemples) ;
- **non trouvé** : impossible de localiser le passage chez nous (dis ce que tu as cherché).

Ne relève pas les simples différences de style quand le sens et les termes concordent : compte-les seulement.

## Sortie

Écris `C:\Users\fxp33\AppData\Local\Temp\claude\s\310930771166\scratchpad\jullien\ecarts\chN.md` (N = ton chapitre), en français, ainsi :

```
# Jullien ch. N — <titre> 

Bilan : X passages comparés · sens: a · terme: b · omission/ajout: c · forme seule: d · non trouvé: e

## Écarts de sens
### <n°>. Jullien p. <page WFZ> — <fichier.md>, <hexagramme ou Xici §>
- 中文 : <le chinois, court>
- Jullien : « … »
- Nous : « … »
- Analyse : …
- Proposition : <correction éventuelle de notre texte, ou « garder »>

## Écarts de terme
(même format, ou tableau : terme chinois | Jullien | nous | occurrences | avis)

## Omissions / ajouts
## Non trouvés
## Remarques générales
(tendances : Jullien glose/condense, notre traduction littérale…, termes récurrents à harmoniser)
```

Citations courtes : juste ce qu'il faut pour voir l'écart. Sois précis et vérifiable (le chinois exact, le fichier). Ta réponse finale : 5 lignes au plus (le bilan et les 3 écarts les plus importants).
