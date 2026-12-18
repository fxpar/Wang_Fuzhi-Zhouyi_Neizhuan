# Découpage et avancement

Règles du découpage (`outils/decouper.py`) :

1. une coupure à chaque fin de chapitre du texte (« 右第…章 », « 右上篇 »…), aux titres 序卦傳 / 雜卦傳 et, pour 4b, à chaque en-tête d'hexagramme (« 巽　 巽上巽下 ») ;
2. un chapitre de plus de 3 000 caractères est recoupé en parts d'environ 2 000, **toujours juste avant un passage du texte classique**, pour ne jamais séparer un passage de son commentaire ;
3. un reste de moins de 300 caractères (fin de volume…) rejoint le morceau précédent.

Résultat : 53 morceaux (9 pour 4b, 44 pour 5a-6b) de 427 à 2 868 caractères. Une IA traduit sans peine 2 000 caractères avec pinyin et annotations ; si un morceau bloque, on peut le recouper à la main à un passage (ligne courte du texte classique).

Statut : ✅ traduit et vérifié · ⏳ à faire · ⛔ refusé (voir [REFUS.md](REFUS.md))

| Morceau | Chapitre | Lignes source | Car. | Début | Statut | Par |
| --- | --- | --- | --- | --- | --- | --- |
| 4b-01 | 巽 | 2-72 | 2868 | 周易內傳卷四下·下經起巽訖未濟 | ✅ | Claude Code (agent) |
| 4b-02 | 兌 | 74-140 | 2267 | 兌  兌下兌上 | ✅ | Claude Code (agent) |
| 4b-03 | 渙 | 142-214 | 2215 | 渙  坎下巽上 | ✅ | Claude Code (agent) |
| 4b-04 | 節 | 216-288 | 1755 | 節  兌下坎上 | ✅ | Claude Code (agent) |
| 4b-05 | 中孚 | 290-362 | 2231 | 中孚  兌下巽上 | ✅ | Claude Code (agent) |
| 4b-06 | 小過 | 364-434 | 2239 | 小過  艮下震上 | ✅ | Claude Code (agent) |
| 4b-07 | 既濟 | 436-454 | 1573 | 既濟  離下坎上 | ✅ | Claude Code (agent) |
| 4b-08 | suite 既濟 | 456-516 | 1597 | 以常理言之，則利貞。 | ✅ | Claude Code (agent) |
| 4b-09 | 未濟 | 518-598 | 2706 | 未濟  坎下離上 | ✅ | Claude Code (agent) |
| 5a-01 | préface + ch. 1 (début) | 2-26 | 2303 | 周易內傳卷五上 | ✅ | Claude Code |
| 5a-02 | ch. 1 (fin) | 28-58 | 2188 | 鼓之以雷霆 | ✅ | Claude Code |
| 5a-03 | ch. 2 | 60-84 | 1298 | 聖人設卦觀象 | ✅ | Claude Code |
| 5a-04 | ch. 3 | 86-110 | 926 | 《彖》者，言乎象者也 | ✅ | Claude Code (agent) |
| 5a-05 | ch. 4 | 112-148 | 2149 | 《易》與天地準 | ✅ | Claude Code (agent) |
| 5a-06 | ch. 5 (début) | 150-164 | 1757 | 一陰一陽之謂道 | ✅ | Claude Code (agent) |
| 5a-07 | ch. 5 (fin) | 166-194 | 2049 | 顯諸仁，藏諸用 | ✅ | Claude Code (agent) |
| 5a-08 | ch. 6 | 196-208 | 865 | 夫《易》廣矣，大矣 | ✅ | Claude Code (agent) |
| 5a-09 | ch. 7 | 210-226 | 845 | 子曰：“《易》其至矣乎 | ✅ | Claude Code (agent) |
| 5b-01 | ch. 8 (début) | 2-38 | 1972 | 周易內傳卷五下 | ✅ | Claude Code (agent) |
| 5b-02 | ch. 8 (fin) | 40-52 | 1094 | 義見《文言》 | ✅ | Claude Code (agent) |
| 5b-03 | ch. 9 (début) | 54-64 | 2116 | 天一、地二 | ✅ | Claude Code (agent) |
| 5b-04 | ch. 9 (fin) | 66-98 | 2226 | 大衍之數五十 | ✅ | Claude Code (agent) |
| 5b-05 | ch. 10 | 100-128 | 2591 | 《易》有聖人之道四焉 | ✅ | Claude Code (agent) |
| 5b-06 | ch. 11 (début) | 130-146 | 1834 | 子曰：夫《易》何為者也 | ✅ | Claude Code (agent) |
| 5b-07 | ch. 11 (fin) | 148-174 | 2197 | 是故《易》有太極 | ✅ | Claude Code (agent) |
| 5b-08 | ch. 12 | 176-212 | 2620 | 《易》曰：“自天佑之 | ✅ | Claude Code (agent) |
| 6a-01 | ch. 1 | 2-40 | 2703 | 周易內傳卷六上 | ✅ | Claude Code (agent) |
| 6a-02 | ch. 2 | 42-96 | 2426 | 古者包犧氏之王夫下也 (sic, pour 王天下) | ✅ | Claude Code (agent) |
| 6a-03 | ch. 3 | 98-110 | 454 | 是故《易》者象也 | ✅ | Claude Code (agent) |
| 6a-04 | ch. 4 | 112-120 | 713 | 陽卦多陰 | ✅ | Claude Code (agent) |
| 6a-05 | ch. 5 (début) | 122-148 | 2501 | 《易》曰：“憧憧往來 | ✅ | Claude Code (agent) |
| 6a-06 | ch. 5 (fin) | 150-182 | 2456 | 子曰：小人不恥不仁 | ✅ | Claude Code (agent) |
| 6a-07 | ch. 6 | 184-200 | 1355 | 子曰：乾坤其《易》之門邪 | ✅ | Claude Code (agent) |
| 6a-08 | ch. 7 | 202-218 | 1538 | 《易》之興也，其於中古乎 | ✅ | Claude Code (agent) |
| 6a-09 | ch. 8 | 220-236 | 1466 | 《易》之為書也不可遠 | ✅ | Claude Code (agent) |
| 6a-10 | ch. 9 | 238-270 | 1309 | 《易》之為書也，原始要終 | ✅ | Claude Code (agent) |
| 6a-11 | ch. 10 | 272-292 | 682 | 《易》之為書也，廣大悉備 | ✅ | Claude Code (agent) |
| 6a-12 | ch. 11 | 294-302 | 427 | 《易》之興也，其當殷之末世 | ✅ | Claude Code (agent) |
| 6a-13 | ch. 12 | 304-338 | 2027 | 夫乾，天下之至健也 | ✅ | Claude Code (agent) |
| 6b-01 | Shuogua, intro + ch. 1 | 2-22 | 1181 | 周易內傳卷六下·說卦傳 | ✅ | Claude Code (agent) |
| 6b-02 | Shuogua ch. 2 | 24-28 | 718 | 昔者聖人之作《易》也 | ✅ | Claude Code (agent) |
| 6b-03 | Shuogua ch. 3 | 30-34 | 452 | 天地定位 | ✅ | Claude Code (agent) |
| 6b-04 | Shuogua ch. 4 | 36-40 | 684 | 數往者順 | ✅ | Claude Code (agent) |
| 6b-05 | Shuogua ch. 5 | 42-46 | 449 | 雷以動之 | ✅ | Claude Code (agent) |
| 6b-06 | Shuogua ch. 6 | 48-52 | 907 | 帝出乎《震》 | ✅ | Claude Code (agent) |
| 6b-07 | Shuogua ch. 7-8 | 54-70 | 689 | 神也者，妙萬物而為言者也 | ✅ | Claude Code (agent) |
| 6b-08 | Shuogua ch. 9-10 | 72-82 | 593 | 《乾》為馬 | ✅ | Claude Code (agent) |
| 6b-09 | Shuogua ch. 11 | 84-92 | 675 | 《乾》，天也，故稱乎父 | ✅ | Claude Code (agent) |
| 6b-10 | Shuogua ch. 12 | 94-126 | 1288 | 《乾》為天，為圜 | ✅ | Claude Code (agent) |
| 6b-11 | Xugua, première partie | 128-132 | 557 | 序卦傳 | ✅ | Claude Code (agent) |
| 6b-12 | Xugua, seconde partie | 134-138 | 727 | 有天地然後有萬物 | ✅ | Claude Code (agent) |
| 6b-13 | Zagua (début) | 140-238 | 2255 | 雜卦傳 | ✅ | Claude Code (agent) |
| 6b-14 | Zagua (fin) | 240-264 | 1597 | 《豐》，多故也 | ✅ | Claude Code (agent) |

## Mise en forme retenue (comme pour 1a-4a)

- un bloc `::: jing` par passage du *Xici* (avec la note de lecture « 斷，丁亂反 » qui le suit), un bloc `::: comm` par groupe de une à trois phrases du commentaire, chacun avec `zh:` (chinois exact), `py:` (pinyin intégral), `fr:` ;
- termes clés annotés `{zh:幾 | py:jī}`, glose éventuelle `{zh:六子 | py:liù zǐ | fr:…}` ;
- noms d'hexagrammes `{{sy:䷀ | zh:乾 | py:Qián}}`, de trigrammes `{{sy:☳ | zh:震 | py:Zhèn}}` (quand Wang parle des « six enfants », des huit trigrammes ou de leurs images naturelles) ; noms propres `{{zh:王弼 | py:Wáng Bì}}` ;
- un intertitre `### Chapitre …` avant chaque chapitre ; le « 右第…章 » final est traduit (« Ci-dessus, le … chapitre ») ;
- caractère manquant : `[?]` dans le pinyin et une remarque entre parenthèses en fin de ligne `fr:`.

Pour l'import dans la liseuse (plus tard) : concaténer les morceaux d'un volume dans l'ordre, ajouter une ligne `---` entre les chapitres si on le souhaite, puis vérifier avec `outils/controle.py`.
