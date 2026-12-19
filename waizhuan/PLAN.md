# Waizhuan : plan de traduction

*Zhouyi Waizhuan* 周易外传 de Wang Fuzhi, volumes 1 à 7 (`original/1.txt` … `7.txt`, copiés de `Documents/_productions/yi jing/wang fuzhi zhou yi WAYzhuan/original`). Même méthode que `../encours/` (Neizhuan 4b-6b). `Zhouyi Xiangda Jie.txt` (周易大象解) est un autre ouvrage : laissé de côté.

Différences avec le Neizhuan : texte en caractères **simplifiés** (gardés tels quels) ; pas de texte classique en blocs, seulement les essais de Wang (blocs `comm`) ; sections par hexagramme (vol. 1-4), par chapitre du Grand Commentaire (5-6), par traité (7), avec des sous-parties 一, 二…

Outils : `python -I -X utf8 waizhuan/outils/decouper.py` (découpage), `python -I -X utf8 waizhuan/outils/verifier.py 1-01` (contrôle), `outils/hexagrammes.tsv` (symbole, nom simplifié, pinyin, nom français).

Résultat : 107 morceaux de 395 à 2 951 caractères (141 581 au total).

| Morceau | Section | Caractères | État |
|---|---|---|---|
| 1-01 | 乾 | 2555 | ✅ Claude Code (essai) |
| 1-02 | (suite) | 2226 | ✅ Claude Code (agent) |
| 1-03 | 坤 | 1761 | ✅ Claude Code (agent) |
| 1-04 | 屯 | 1461 | ✅ Claude Code (agent) |
| 1-05 | 蒙 | 922 | ✅ Claude Code (agent) |
| 1-06 | 需 | 643 | ✅ Claude Code (agent) |
| 1-07 | 讼 | 561 | ✅ Claude Code (agent) |
| 1-08 | 师 | 568 | ✅ Claude Code (agent) |
| 1-09 | 比 | 509 | ✅ Claude Code (agent) |
| 1-10 | 小畜 | 743 | ✅ Claude Code (agent) |
| 1-11 | 履 | 811 | ✅ Claude Code (agent) |
| 1-12 | 泰 | 1500 | ✅ Claude Code (agent) |
| 1-13 | 否 | 1907 | ✅ Claude Code (agent) |
| 2-01 | 同人 | 395 | ✅ Claude Code (agent) |
| 2-02 | 大有 | 1458 | ✅ Claude Code (agent) |
| 2-03 | 谦 | 732 | ✅ Claude Code (agent) |
| 2-04 | 豫 | 517 | ✅ Claude Code (agent) |
| 2-05 | 随 | 705 | ✅ Claude Code (agent) |
| 2-06 | 蛊 | 434 | ✅ Claude Code (agent) |
| 2-07 | 临 | 1248 | ✅ Claude Code (agent) |
| 2-08 | 观 | 1120 | ✅ Claude Code (agent) |
| 2-09 | 噬嗑 | 502 | ✅ Claude Code (agent) |
| 2-10 | 贲 | 1883 | ✅ Claude Code (agent) |
| 2-11 | 剥 | 1146 | ✅ Claude Code (agent) |
| 2-12 | 复 | 2272 | ✅ Claude Code (agent) |
| 2-13 | 无妄 | 2636 | ✅ Claude Code (agent) |
| 2-14 | 大畜 | 910 | ✅ Claude Code (agent) |
| 2-15 | 颐 | 1571 | ✅ Claude Code (agent) |
| 2-16 | 大过 | 797 | ✅ Claude Code (agent) |
| 2-17 | 坎 | 1192 | ✅ Claude Code (agent) |
| 2-18 | 离 | 824 | ✅ Claude Code (agent) |
| 3-01 | 咸 | 1216 | ✅ Claude Code (agent) |
| 3-02 | 恒 | 851 | ✅ Claude Code (agent) |
| 3-03 | 遁 | 620 | ✅ Claude Code (agent) |
| 3-04 | 大壮 | 876 | ✅ Claude Code (agent) |
| 3-05 | 晋 | 491 | ✅ Claude Code (agent) |
| 3-06 | 明夷 | 1041 | ✅ Claude Code (agent) |
| 3-07 | 家人 | 786 | ✅ Claude Code (agent) |
| 3-08 | 睽 | 1537 | ✅ Claude Code (agent) |
| 3-09 | 蹇 | 1152 | ✅ Claude Code (agent) |
| 3-10 | 解 | 1138 | ✅ Claude Code (agent) |
| 3-11 | 损 | 1060 | ✅ Claude Code (agent) |
| 3-12 | 益 | 1290 | ✅ Claude Code (agent) |
| 3-13 | 夬 | 640 | ✅ Claude Code (agent) |
| 3-14 | 姤 | 918 | ✅ Claude Code (agent) |
| 3-15 | 萃 | 758 | ✅ Claude Code (agent) |
| 3-16 | 升 | 733 | ✅ Claude Code (agent) |
| 3-17 | 困 | 2365 | ✅ Claude Code (agent) |
| 3-18 | 井 | 1468 | ✅ Claude Code (agent) |
| 4-01 | 革 | 840 | ✅ Claude Code (agent) |
| 4-02 | 鼎 | 762 | ✅ Claude Code (agent) |
| 4-03 | 震 | 1594 | ✅ Claude Code (agent) |
| 4-04 | 艮 | 2775 | ✅ Claude Code (agent) |
| 4-05 | 渐 | 1009 | ✅ Claude Code (agent) |
| 4-06 | 归妹 | 638 | ✅ Claude Code (agent) |
| 4-07 | 丰 | 716 | ✅ Claude Code (agent) |
| 4-08 | 旅 | 979 | ✅ Claude Code (agent) |
| 4-09 | 巽 | 565 | ✅ Claude Code (agent) |
| 4-10 | 兑 | 1401 | ✅ Claude Code (agent) |
| 4-11 | 涣 | 710 | ✅ Claude Code (agent) |
| 4-12 | 节 | 694 | ✅ Claude Code (agent) |
| 4-13 | 中孚 | 719 | ✅ Claude Code (agent) |
| 4-14 | 小过 | 1028 | ✅ Claude Code (agent) |
| 4-15 | 既济 | 1272 | ✅ Claude Code (agent) |
| 4-16 | 未济 | 2338 | ✅ Claude Code (agent) |
| 4-17 | (suite) | 1539 | ✅ Claude Code (agent) |
| 5-01 | (suite) | 2063 | ✅ Claude Code (agent) |
| 5-02 | (suite) | 1360 | ✅ Claude Code (agent) |
| 5-03 | (suite) | 1962 | ✅ Claude Code (agent) |
| 5-04 | 第二章 | 1452 | ✅ Claude Code (agent) |
| 5-05 | 第三章 | 1210 | ✅ Claude Code (agent) |
| 5-06 | 第四章 | 2369 | ✅ Claude Code (agent) |
| 5-07 | 第五章 | 1662 | ✅ Claude Code (agent) |
| 5-08 | (suite) | 1530 | ✅ Claude Code (agent) |
| 5-09 | 第六章 | 1309 | ✅ Claude Code (agent) |
| 5-10 | 第七章 | 1184 | ✅ Claude Code (agent) |
| 5-11 | 第八章 | 1081 | ✅ Claude Code (agent) |
| 5-12 | 第九章 | 2814 | ✅ Claude Code (agent) |
| 5-13 | 第十章 | 1001 | ✅ Claude Code (agent) |
| 5-14 | 第十一章 | 1197 | ✅ Claude Code (agent) |
| 5-15 | 第十二章 | 2025 | ✅ Claude Code (agent) |
| 6-01 | (suite) | 2463 | ✅ Claude Code (agent) |
| 6-02 | 第二章 | 1270 | ✅ Claude Code (agent) |
| 6-03 | 第三章 | 967 | ✅ Claude Code (agent) |
| 6-04 | 第四章 | 994 | ✅ Claude Code (agent) |
| 6-05 | 第五章 | 2951 | ✅ Claude Code (agent) |
| 6-06 | (suite) | 2473 | ✅ Claude Code (agent) |
| 6-07 | 第六章 | 1567 | ✅ Claude Code (agent) |
| 6-08 | 第七章 | 1434 | ✅ Claude Code (agent) |
| 6-09 | 第八章 | 720 | ✅ Claude Code (agent) |
| 6-10 | 第九章 | 1636 | ✅ Claude Code (agent) |
| 6-11 | 第十章 | 1267 | ✅ Claude Code (agent) |
| 6-12 | 第十一章 | 1012 | ✅ Claude Code (agent) |
| 6-13 | 第十二章 | 1472 | ✅ Claude Code (agent) |
| 7-01 | 说卦传 | 1751 | ✅ Claude Code (agent) |
| 7-02 | (suite) | 1400 | ✅ Claude Code (agent) |
| 7-03 | (suite) | 2049 | ✅ Claude Code (agent) |
| 7-04 | (suite) | 1640 | ✅ Claude Code (agent) |
| 7-05 | (suite) | 1335 | ✅ Claude Code (agent) |
| 7-06 | (suite) | 1173 | ✅ Claude Code (agent) |
| 7-07 | 序卦传 | 1855 | ✅ Claude Code (agent) |
| 7-08 | (suite) | 1856 | ✅ Claude Code (agent) |
| 7-09 | (suite) | 2087 | ✅ Claude Code (agent) |
| 7-10 | (suite) | 1829 | ✅ Claude Code (agent) |
| 7-11 | (suite) | 2025 | ✅ Claude Code (agent) |
| 7-12 | (suite) | 1468 | ✅ Claude Code (agent) |
| 7-13 | 杂卦传 | 1640 | ✅ Claude Code (agent) |
