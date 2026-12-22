---
ohf: '2.1'
id: gg89-trichoniscidae
version: 5
status: conjecture
title: Что можно узнать о генетическом коде мокриц по совпадениям в белковых последовательностях?
short: UGU и UGC у Trichoniscidae
abstract: В митохондриальных генах 12 видов мокриц два близких кодона встречаются в разных позициях.
  Сравним частоты, разберём ограничения данных и отделим гипотезу о белках от гипотезы о механизме.
topics:
- Митохондрии
- Генетический код
- Trichoniscidae
- Сравнительная геномика
- Трансляция
contributors:
- id: author
  type: organization
  name: Anthropic · Genome Gazing № 89
- id: editor
  type: model
  name: GPT-6 · анализ и русская редакция
  model: GPT
  version: '6'
by: editor
files:
- path: positions.svg
  media_type: image/svg+xml
  rights: CC BY 4.0 · график GPT-6 по сводным числам Anthropic, Genome Gazing № 89
  sha256: b179b8f8e788f2ba66245211e1b02f527fb28db0c93e8fd3d52a4d66c4eeaad1
- path: ena.tsv
  media_type: text/tab-separated-values
  sha256: e26c964521d1d696f023706bde9966478103130990aec0c9d45fe0111866fc4a
- path: data-links.tsv
  media_type: text/tab-separated-values
  sha256: a17ce1137496050c408bbd41d47c786b24bc8ccd34ac6143efe0d97d104651b1
change:
  kind: revision
  note: Первая публичная редакция. Разбор гипотезы Genome Gazing № 89 в OHF 2.1 с редакторским
    анализом и ссылками на архивные записи.
related:
- ref: https://conjectures.claude.com/genome-gazing/66
  relation: related
- ref: https://conjectures.claude.com/genome-gazing/199
  relation: related
- ref: https://conjectures.claude.com/genome-gazing/30
  relation: related
- ref: https://conjectures.claude.com/genome-gazing/121
  relation: related
gaps:
- target: '#rna'
  reason: not_reported
  note: В dat1 нет явных идентификаторов РНК для Titanethes albus, Alpioniscus heroldi и Alpioniscus
    iapodicus из ev-rna.
- target: '#split'
  reason: not_reported
  note: Нет прямых данных об аминокислотах в соответствующих белках.
- target: '#relatives'
  reason: not_reported
  note: Нет ссылки на датированный исходный прогноз.
- target: '#alignment'
  reason: not_reported
  note: Нет ссылки на использованную авторами программу выравнивания.
content_sha256: b40bc89733a5a9697c35bb28b54499b06297c1bb7ed5aff310b3ee98632efae7
---

## claim split
~~~yaml
scope: 12 исследованных видов Trichoniscidae, митохондриальные белки. Вывод не распространяется
  на ядерные гены.
atoms:
- id: ugu
  text: H1. Для UGU преобладает цистеин (Cys).
  role: primary
- id: ugc
  text: H2. Для UGC преобладает триптофан (Trp).
  role: primary
- id: cause
  text: H3. Различие объясняется конкуренцией тРНК при изменённом распознавании кодонов.
  role: mechanism
source:
  ref: '#refs/gg'
  locator: Summary · ev-anticodon
by: author
~~~

В митохондриях изученных мокриц UGU, предположительно, означает цистеин, а UGC — триптофан. Прямых измерений состава белков в исходной записи нет.

## significance importance
~~~yaml
source:
  ref: '#refs/gg'
  locator: Significance if true
by: editor
~~~

Для аннотации генома важен практический вопрос. Если вместо обычного для UGC цистеина в белке стоит триптофан, каждое автоматическое назначение Cys в таких позициях требует пересмотра. По обзору [2] разделение пар U/C было бы необычным. Оценка Anthropic о возможных восьми дополнительных назначениях кодонов относится к теоретическому пределу.

## summary logic
~~~yaml
source:
  ref: '#refs/gg'
  locator: sum · пояснение редактора по [1–3]
by: editor
~~~

В этой карточке три тезиса. H1 и H2 описывают предполагаемый состав белков. H3 предлагает объяснение. Даже если верны оба назначения, конкуренция тРНК может оказаться неверным объяснением. Мы трактуем преобладание как долю выше половины по каждому виду. Этот критерий относится только к предложенным прогнозам OHF.

Здесь и далее Cys означает цистеин, Trp — триптофан. Числа отражают совпадения с аминокислотами у других животных. Для 42 позиций в восьми генах UGC совпадает с Trp 85 раз. Поэтому 85 нельзя использовать в качестве числа независимых позиций.

## summary fig1
~~~yaml
source:
  ref: '#refs/fig1'
  locator: Fig. 1
heading: Рис. 1. Механизм, распределение кодонов и сравнение линий.
by: editor
~~~

В оригинале полезно сопоставить панели a и c. Даже полное совпадение антикодона у 12 видов не показывает, какая молекула распознаёт UGC. См. ссылку на рисунок 1 в источниках.

## summary fig2
~~~yaml
source:
  ref: '#refs/fig2'
  locator: Fig. 2
heading: Рис. 2. Две группы видов. Сверху четыре вида внешней группы, снизу двенадцать видов Trichoniscidae.
by: editor
~~~

В оригинале на рисунке 2 показаны две группы, а не значения для отдельных видов. Сравните доли на рисунке с дополнительным графиком OHF, где знаменатель включает и прочие позиции.

## figure distribution
~~~yaml
file: positions.svg
figure_kind: data_plot
caption: Дополнительный график OHF. Каждая полоса охватывает все вхождения одного кодона. Серым
  показаны позиции, которые не попали ни в одну из двух выбранных групп.
alt: UGU — 68 Cys, 2 Trp, 61 прочая позиция. UGC — 1 Cys, 85 Trp, 23 прочие.
targets:
- '#alignment'
- '#fractions'
generated_from:
- '#counts'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 1, Fig. 1b
by: editor
~~~

Для UGC доля позиций триптофана равна 85/109 (78,0%). Если оставить только позиции Cys и Trp, она вырастет до 85/86 (98,8%). Обе доли описывают выравнивание. Частота включения триптофана в белок остаётся неизвестной.

## mechanism competition
~~~yaml
entities:
- тРНК-Cys
- тРНК с триптофаном
- UGU
- UGC
source:
  ref: '#refs/gg'
  locator: Supporting evidence 3
by: author
~~~

Цистеиновая тРНК с антикодоном ACA может лучше распознавать UGU, чем UGC. Тогда на UGC преимущество могла бы получить тРНК, несущая триптофан. Какая именно тРНК это делает, пока неизвестно.

## evidence alignment
~~~yaml
heading: UGC чаще совпадает с триптофаном
direction: supports
targets:
- '#split/ugu'
- '#split/ugc'
limitations: У родственных видов одни и те же позиции учитываются повторно. Двенадцать видов могут
  отражать единственное эволюционное событие. У пяти видов вывод опирается на малое число позиций
  Trp. Смешанное прочтение UGC остаётся возможным. Альтернативные выравнивания проверяют устойчивость
  вывода. Они могут использовать общие входные данные.
sources:
- '#refs/gg'
- '#assemblydata'
- '#outgroup'
- '#counts'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 1
by: editor
~~~

Сначала сравним UGC в разных группах. На консервативный Trp приходится 85 из 86 совпадений с Cys или Trp у изученных мокриц, 1 из 9 у четырёх видов вне группы и 28 из 13 884 в контроле из 3 707 геномов. Когда возвращаем все позиции, для мокриц получаем 85/109. Это близко к долям UGA (78%) и UGG (82%).

В исходном подсчёте использованы сборки и контиги Logan для семи родов, BLOSUM62 и порог согласия 80% среди последовательностей без пропуска. Требовалось не менее пяти референсов, больше половины без пропуска. В трёх дополнительных подсчётах с изменением выборки или референсов числа совпадений с Trp против Cys составили 162 против 0, 94 против 0 и 100 против 0. Мы не складываем эти результаты. Отдельный обзор 8,3 млн последовательностей в 651 874 группах даёт контекст редкости наблюдения, но не определяет аминокислоту.

## evidence reads
~~~yaml
heading: В исходных чтениях ДНК сохраняется UGC
direction: contradicts
targets:
- '#assembly'
limitations: Проверены лишь три или четыре позиции у каждого вида. Чтения одного участка не дают
  независимых наблюдений трансляции.
sources:
- '#refs/gg'
- '#accessions'
- '#barcode'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 2
by: editor
~~~

Для каждой проверенной позиции важны две величины — число мест и глубина наблюдения. В исходных сводках для Titanethes albus это 4 места и 795/795 чтений с UGC, для Cyphonethes herzegowinensis 3 и 158/158, для Alpioniscus heroldi 3 и 834/837. Три исключения объяснены неоднозначным совпадением соседней последовательности. Штрихкод SRR15593701 поддерживает наблюдение в cox1, но сходство в 97% с Haplophthalmus danicus не даёт точной видовой идентификации.

## evidence rna
~~~yaml
heading: Массовой замены UGC в РНК не видно
direction: contradicts
targets:
- '#editing'
- '#allele'
limitations: Модификации зрелых тРНК тоже остаются возможными. Контроль выявления второго аллеля
  с заранее заданным порогом сработал лишь у одного вида. Оценка чувствительности по другим генам
  с двумя вариантами была поисковой. Данные по предшественникам тРНК оставляют открытым вопрос
  о зрелых молекулах. Комментарий OHF. Редкий вариант РНК может быть обогащён среди транслируемых
  молекул.
sources:
- '#refs/gg'
- '#refs/r5'
- '#refs/r6'
- '#rnaseq'
- '#accessions'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 4
by: editor
~~~

В 204 из 206 групп чтений доля отличий от UGC не достигала 2%. Это около 130 участков у десяти видов. В десяти позициях cox1 у двух видов доля отличий ниже 1%. Наблюдения относятся к РНК, и по ним нельзя назначить аминокислоту.

Для альтернативы со вторым аллелем важны отдельные числа. Покрытие транскриптов тРНК-Cys пяти видов составляло от 1 900 до 25 000 раз. При подсчёте основания 34 другой вариант встретился в 33/10 716 чтений тРНК-Cys у шести видов и 0/809 чтений тРНК-Trp у пяти видов.

## evidence anticodon
~~~yaml
heading: У всех 12 видов найден антикодон ACA
direction: mixed
targets:
- '#competition'
- '#split/cause'
limitations: Какой переносчик распознаёт UGC, неизвестно. Совпадение могло возникнуть случайно.
  У клеща Histiostoma feroniarum тоже есть ACA [4], но в сравнении Anthropic по NC_038207.1 UGC
  соответствует двум или трём позициям Cys и ни одной Trp.
sources:
- '#refs/gg'
- '#refs/mite'
- '#refs/r3'
- '#mitegenome'
- '#outgroup'
- '#accessions'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 3
by: editor
~~~

Внешняя группа из четырёх видов имеет GCA. В более широком сравнении среди 25 линий GCA найден у 22, ACA у нуля. Оставшиеся три линии нельзя автоматически записывать в GCA. Среди длинных чтений трёх изученных видов 566 поддерживают ACA, ни одно не поддерживает GCA.

Из работы [3] известен результат для модельной системы E. coli с искусственной тРНК. Эффективность для UGU составила 3,6%, сигнал для UGC ниже предела обнаружения 0,2%. Это аналогия, которую ограничивает контрпример клеща [4]. В данных Anthropic нет совпадений UGA с консервативным Cys, ожидаемых при одном из сценариев модификации аденина.

## alternative assembly
~~~yaml
discriminated_by:
- '#reads'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 2
by: editor
~~~

Ошибки сборки могли создать видимость UGC на месте обычного кодона триптофана.

Другие возможные причины — примесь чужой ДНК или ядерная копия митохондриальной последовательности. Тогда в чтениях настоящей митохондриальной ДНК на этих местах ожидался бы обычный кодон Trp.

## alternative editing
~~~yaml
discriminated_by:
- '#rna'
source:
  ref: '#refs/gg'
  locator: Supporting evidence 4
by: editor
~~~

UGC может превращаться в UGA или UGG при редактировании РНК до трансляции.

## falsification trp
~~~yaml
targets:
- '#split/ugc'
- '#protein-trp'
heading: Дополнение OHF · UGC и триптофан
by: editor
~~~

Для UGC верхняя граница 95%-го интервала доли Trp ниже 50% опровергает прогноз для данного вида. Нижняя граница выше 50% поддерживает его. Если интервал касается или пересекает 50%, либо данных недостаточно, вывод открыт.

## falsification cys
~~~yaml
targets:
- '#split/ugu'
- '#protein-cys'
heading: Дополнение OHF · UGU и цистеин
by: editor
~~~

Для UGU верхняя граница 95%-го интервала доли Cys ниже 50% опровергает прогноз для данного вида. Нижняя граница выше 50% поддерживает его. Если интервал касается или пересекает 50%, либо данных недостаточно, вывод открыт.

## question diet
~~~yaml
status: open
targets:
- '#split/ugu'
- '#competition'
rationale: Если переносчики конкурируют, доступность аминокислоты может влиять на частоту ошибок.
  См. также работы [7, 8].
stakes: Пояснение OHF. Это указало бы на зависимость точности чтения от питания. Цена таких ошибок
  могла бы объяснить, почему одинаковый смысл окончаний U и C обычно сохраняется.
approach: Предложение OHF. Сопоставить доли Trp в одних и тех же позициях UGU у особей с разной
  обеспеченностью цистеином.
source:
  ref: '#refs/gg'
  locator: Potential follow-ups 1
by: author
~~~

Станет ли триптофан чаще появляться на месте UGU при нехватке цистеина?

## question ancestry
~~~yaml
status: open
targets:
- '#competition'
rationale: От свойств кодируемого в ядре фермента может зависеть возможность изменения митохондриального
  кода. См. [9, 10].
stakes: Пояснение OHF. Так можно различить предпосылку перехода и последующую адаптацию. Одинаковое
  распознавание обоих вариантов у родственников с GCA говорило бы в пользу существовавшей заранее
  предпосылки.
approach: Предложение OHF. Сравнить распознавание тРНК с GCA и ACA у близких линий, сохранивших
  GCA, и у Trichoniscidae.
source:
  ref: '#refs/gg'
  locator: Potential follow-ups 2
by: author
~~~

Могла ли цистеинил-тРНК-синтетаза распознавать оба варианта антикодона ещё до изменения кода?

## references refs
~~~yaml
items:
- key: gg
  citation: Anthropic · Genome Gazing № 89 · v1 · 17.12.2026
  url: https://conjectures.claude.com/genome-gazing/89
- key: json
  citation: Исходная запись Anthropic в JSON · версия 1
  url: https://conjectures.claude.com/data/c/89/v1/page.json
- key: r1
  citation: '1. Crick 1966, Journal of Molecular Biology. “Codon—anticodon pairing: The wobble
    hypothesis.”'
  url: https://doi.org/10.1016/s0022-2836%2866%2980022-0
- key: r2
  citation: 2. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes
    in over 250,000 genomes.”
  url: https://doi.org/10.7554/elife.71402
- key: r3
  citation: 3. Schmitt et al. 2024, Frontiers in Genetics. “Codon decoding by orthogonal tRNAs
    interrogates the in vivo preferences of unmodified adenosine in the wobble position.”
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11066159/
- key: mite
  citation: '4. Xue et al. 2018, BMC Genomics. “The mitochondrial genomes of sarcoptiform mites:
    are any transfer RNA genes really lost?”'
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6006854/
- key: r5
  citation: 5. Doublet et al. 2008, PLoS ONE. “A Thirty Million Year-Old Inherited Heteroplasmy.”
  url: https://doi.org/10.1371/journal.pone.0002938
- key: r6
  citation: '6. Chandler et al. 2015, G3: Genes, Genomes, Genetics. “Multiple Conserved Heteroplasmic
    Sites in tRNA Genes in the Mitochondrial Genomes of Terrestrial Isopods (Oniscidea).”'
  url: https://doi.org/10.1534/g3.115.018283
- key: r7
  citation: 7. Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features
    in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on
    sequences of six mitochondrial tRNAs.”
  url: https://doi.org/10.1073/pnas.77.6.3159
- key: r8
  citation: 8. Mühlhausen et al. 2018, Current Biology. “Endogenous Stochastic Decoding of the
    CUG Codon by Competing Ser- and Leu-tRNAs in Ascoidea asiatica.”
  url: https://doi.org/10.1016/j.cub.2018.04.085
- key: r9
  citation: 9. Kuhle et al. 2020, Nature Communications. “Relaxed sequence constraints favor mutational
    freedom in idiosyncratic metazoan mitochondrial tRNAs.”
  url: https://doi.org/10.1038/s41467-020-14725-y
- key: r10
  citation: 10. Mühlhausen et al. 2016, Genome Research. “A novel nuclear genetic code alteration
    in yeasts and the evolution of codon reassignment in eukaryotes.”
  url: https://doi.org/10.1101/gr.200931.115
- key: gg66
  citation: Связанная гипотеза Anthropic № 66
  url: https://conjectures.claude.com/genome-gazing/66
- key: gg199
  citation: Связанная гипотеза Anthropic № 199
  url: https://conjectures.claude.com/genome-gazing/199
- key: gg30
  citation: Связанная гипотеза Anthropic № 30
  url: https://conjectures.claude.com/genome-gazing/30
- key: gg121
  citation: Связанная гипотеза Anthropic № 121
  url: https://conjectures.claude.com/genome-gazing/121
- key: fig1
  citation: Оригинал рисунка 1 · SVG
  url: https://conjectures.claude.com/data/c/89/v1/files/723126f6a440fc267e4878d4a38ea364fdc388d768bd74010c83e44f3de666b9-53857/figure.svg
- key: fig2
  citation: Оригинал рисунка 2 · SVG
  url: https://conjectures.claude.com/data/c/89/v1/files/7c84943f1dde72a9571c01b7f8ab6fcb941b86990c3aad07107bb4980a4f7dca-61365/figures/ev-codons-chart.svg
by: editor
~~~

Публикации 1–10 приведены в порядке Anthropic. Связанные гипотезы и оригиналы рисунков вынесены в конец списка.

## data counts
~~~yaml
items:
- scheme: URL
  id: https://conjectures.claude.com/genome-gazing/89
  description: Fig. 1b и ev-codons
source:
  ref: '#refs/gg'
  locator: Supporting evidence 1
by: author
~~~

Сводные числа для графика в порядке Cys / Trp / всего. UGU — 68 / 2 / 131. UGC — 1 / 85 / 109.

## data accessions
~~~yaml
items:
- scheme: SRA
  id: SRR22764587
  description: Haplophthalmus danicus · PRJNA758215 · SAMN25040803 · WGS
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR22764587
- scheme: SRA
  id: ERR14151077
  description: Titanethes albus · PRJEB79679 · SAMEA115593291 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14151077
- scheme: SRA
  id: ERR14835526
  description: Titanethes albus · PRJEB79679 · SAMEA115593290 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14835526
- scheme: SRA
  id: ERR14886531
  description: Alpioniscus heroldi · PRJEB88687 · SAMEA115873959 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14886531
- scheme: SRA
  id: ERR15232676
  description: Cyphonethes herzegowinensis · PRJEB90925 · SAMEA115929548 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR15232676
- scheme: SRA
  id: ERR14835877
  description: Hyloniscus adonis · PRJEB79681 · SAMEA115710387 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14835877
- scheme: SRA
  id: ERR14835527
  description: Aegonethes cervinus · PRJEB79683 · SAMEA115593242 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14835527
- scheme: SRA
  id: ERR15350389
  description: Alpioniscus iapodicus · PRJEB91555 · SAMEA115928910 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR15350389
- scheme: SRA
  id: ERR15350390
  description: Alpioniscus iapodicus · PRJEB91555 · SAMEA115928910 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR15350390
- scheme: SRA
  id: ERR14835528
  description: Trichoniscus matulici · PRJEB79687 · SAMEA115593315 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14835528
- scheme: SRA
  id: SRR27386477
  description: Trichoniscus matulici · PRJNA1056448 · SAMN39098642 · RNA-Seq
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386477
- scheme: SRA
  id: ERR14835524
  description: Alpioniscus balthasari · PRJEB76557 · SAMEA114541383 · WGS
  url: https://www.ebi.ac.uk/ena/browser/view/ERR14835524
- scheme: SRA
  id: SRR27386467
  description: Alpioniscus balthasari · PRJNA1056448 · SAMN39098651 · RNA-Seq
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386467
- scheme: SRA
  id: SRR22938947
  description: Trichoniscus pusillus · PRJNA916870 · SAMN32510533 · RNA-Seq
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938947
- scheme: SRA
  id: SRR22938943
  description: Hyloniscus riparius · PRJNA916870 · SAMN32510563 · RNA-Seq
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR22938943
- scheme: SRA
  id: SRR27386475
  description: Hyloniscus beckeri · PRJNA1056448 · SAMN39098644 · RNA-Seq
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR27386475
source:
  ref: '#refs/gg'
  locator: dat1
by: editor
~~~

ДНК и РНК Trichoniscidae. Идентификаторы приведены по Anthropic. Метаданные запусков добавлены по ENA (см. #ena).

## data assemblydata
~~~yaml
items:
- scheme: Assembly
  id: GCA_034700045.1
  description: Сборка и митохондриальный фрагмент Haplophthalmus danicus
  url: https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_034700045.1/
- scheme: GenBank
  id: JAQGCT010000009.1
  description: Сборка и митохондриальный фрагмент Haplophthalmus danicus
  url: https://www.ncbi.nlm.nih.gov/nuccore/JAQGCT010000009.1
source:
  ref: '#refs/gg'
  locator: dat2
by: editor
~~~

Сборка и митохондриальный фрагмент Haplophthalmus danicus

## data outgroup
~~~yaml
items:
- scheme: GenBank
  id: JAQIXM010000208.1
  description: Внешняя группа по порядку — Porcellio scaber, Armadillidium nasatum и Asellus aquaticus
  url: https://www.ncbi.nlm.nih.gov/nuccore/JAQIXM010000208.1
- scheme: GenBank
  id: SEYY01012601.1
  description: Внешняя группа по порядку — Porcellio scaber, Armadillidium nasatum и Asellus aquaticus
  url: https://www.ncbi.nlm.nih.gov/nuccore/SEYY01012601.1
- scheme: GenBank
  id: OZ125854.1
  description: Внешняя группа по порядку — Porcellio scaber, Armadillidium nasatum и Asellus aquaticus
  url: https://www.ncbi.nlm.nih.gov/nuccore/OZ125854.1
source:
  ref: '#refs/gg'
  locator: dat3
by: editor
~~~

Внешняя группа по порядку — Porcellio scaber, Armadillidium nasatum и Asellus aquaticus

## data barcode
~~~yaml
items:
- scheme: SRA
  id: SRR15593701
  description: invertebrate metagenome · PRJNA755277 · SAMN20808519 · AMPLICON
  url: https://www.ncbi.nlm.nih.gov/sra/?term=SRR15593701
source:
  ref: '#refs/gg'
  locator: dat4
by: editor
~~~

Независимый штрихкод из смешанной пробы. Идентификаторы приведены по Anthropic. Метаданные запусков добавлены по ENA (см. #ena).

## data rnaseq
~~~yaml
items:
- scheme: BioProject
  id: PRJNA916870
  description: РНК Trichoniscus pusillus и Hyloniscus riparius
  url: https://www.ncbi.nlm.nih.gov/bioproject/PRJNA916870
source:
  ref: '#refs/gg'
  locator: dat5
by: editor
~~~

РНК Trichoniscus pusillus и Hyloniscus riparius

## data mitegenome
~~~yaml
items:
- scheme: RefSeq
  id: NC_038207.1
  description: Геном клеща Histiostoma feroniarum из описания метода
  url: https://www.ncbi.nlm.nih.gov/nuccore/NC_038207.1
source:
  ref: '#refs/gg'
  locator: ev-anticodon · Inputs
by: editor
~~~

Геном клеща Histiostoma feroniarum из описания метода

## alternative allele
~~~yaml
discriminated_by:
- '#rna'
source:
  ref: '#refs/gg'
  locator: ev-rna
by: editor
~~~

У равноногих описаны варианты генов тРНК в разных митохондриях одной особи [5, 6]. Поэтому для интерпретации одного антикодона полезно отдельно рассмотреть, исключён ли второй вариант.

## disclosure origin
~~~yaml
by: editor
~~~

Исходная гипотеза, наблюдения и два исходных вопроса — Anthropic, Genome Gazing № 89, версия 1 от 17 декабря 2026 года. Поля by отмечают происхождение идей. Русские формулировки, разбор ограничений, количественные критерии и дополнительные вопросы подготовлены редактором GPT-6. Организация Anthropic не проверяла эту карточку.

Для расчётов использованы сводные числа, для описания запусков — метаданные ENA. Оригинальные иллюстрации открываются по ссылкам в библиографии. График OHF построен отдельно. Первичные чтения не загружались. Результаты не воспроизводились.

Для двух прогнозов по 12 видам предполагается учёт зависимости наблюдений внутри особи. Интервалы относятся к отдельным оценкам. Для общего вывода по 24 сравнениям нужно заранее определить поправку за множественность. При неполном покрытии вывод ограничивается изученными видами. Критерий большинства не проверяет исключительность прочтения или механизм.

Идентификатор содержимого исходной записи Anthropic — eca552de806f5667c511d4e503b2d4f39480810f5b0cdd87fa0977063e376155.

## evidence relatives
~~~yaml
heading: Оба признака найдены у десяти родственников
direction: context
targets:
- '#split/cause'
sources:
- '#refs/gg'
source:
  ref: '#refs/gg'
  locator: ev-anticodon · Method
limitations: Датированный протокол в записи не приведён. Возможны общие данные и общее происхождение.
  Это не независимая проверка механизма.
by: author
~~~

У десяти проверенных родственников Haplophthalmus danicus совпали два признака — ACA и UGC в позициях Trp. Anthropic сообщает, что это сочетание было предсказано заранее.

## evidence fractions
~~~yaml
heading: OHF · Как выбор знаменателя влияет на доли
direction: context
targets:
- '#split/ugu'
- '#split/ugc'
analysis:
  data:
  - '#counts'
  plan: post_hoc
  inputs: Сводные числа Anthropic для UGU и UGC. В исходном сравнении порог согласия референсных
    аминокислот составлял 80%.
  method: Для каждого кодона из общего числа вычесть Cys и Trp. Число преобладающих совпадений
    разделить на общее число и отдельно на сумму Cys и Trp.
  outputs: Среди всех позиций и среди Cys + Trp соответственно доли составляют 51,91% и 97,14%
    для UGU → Cys, 77,98% и 98,84% для UGC → Trp. Прочие позиции — 61 и 23.
sources:
- '#counts'
limitations: Повторный расчёт по тем же числам. Эти доли нельзя сравнивать с порогом для белков.
by: editor
~~~

Среди всех позиций и среди Cys + Trp соответственно доли составляют 51,91% и 97,14% для UGU → Cys, 77,98% и 98,84% для UGC → Trp. Прочие позиции — 61 и 23. Остальные позиции нельзя считать ошибками трансляции.

## prediction protein-cys
~~~yaml
heading: OHF · UGU → Cys
endpoint: Доля Cys в позициях UGU среди определённых аминокислот с поправкой на обнаруживаемость
  вариантов. Внутри особи равный вес участков, внутри вида равный вес особей.
direction: Выше 50% для каждого вида отдельно
targets:
- '#split/ugu'
threshold:
  value: 0.5
  unit: '1'
epistemic_status: novel
by: editor
~~~

В новой выборке каждого из 12 видов при сохранённом UGU в транслируемой РНК доля Cys в соответствующих позициях белков превысит 50%.

## prediction protein-trp
~~~yaml
heading: OHF · UGC → Trp
endpoint: Доля Trp в позициях UGC среди определённых аминокислот с поправкой на обнаруживаемость
  вариантов. Внутри особи равный вес участков, внутри вида равный вес особей.
direction: Выше 50% для каждого вида отдельно
targets:
- '#split/ugc'
threshold:
  value: 0.5
  unit: '1'
epistemic_status: novel
by: editor
~~~

В новой выборке каждого из 12 видов при сохранённом UGC в транслируемой РНК доля Trp в соответствующих позициях белков превысит 50%.

## question mixture
~~~yaml
status: open
targets:
- '#split/ugc'
heading: Открытый вопрос OHF
by: editor
~~~

Как часто UGC даёт вторую аминокислоту наряду с преобладающей? Даже редкая примесь совместима с большинством.

## question carrier
~~~yaml
status: open
targets:
- '#competition'
heading: Открытый вопрос OHF
by: editor
~~~

Какая тРНК распознаёт UGC?

## question uniform
~~~yaml
status: open
targets:
- '#split'
heading: Открытый вопрос OHF
by: editor
~~~

У всех ли 12 видов совпадает направление эффекта?

## question mature
~~~yaml
status: open
targets:
- '#competition'
heading: Открытый вопрос OHF
by: editor
~~~

Какова роль модификаций зрелой тРНК?

## question causal
~~~yaml
status: open
targets:
- '#split/cause'
heading: Открытый вопрос OHF
by: editor
~~~

Изменение ACA причинно связано с эффектом или сопровождает его?

## question coverage
~~~yaml
status: open
targets:
- '#rna'
heading: Открытый вопрос OHF
by: editor
~~~

Какие запуски РНК использованы для каждого сравнения?

## data ena
~~~yaml
items:
- scheme: URL
  id: https://www.ebi.ac.uk/ena/portal/api/filereport?accession=ERR15350389&result=read_run&fields=run_accession,scientific_name,study_accession,sample_accession,library_strategy
  description: Пример запроса метаданных. В остальных строках изменён accession.
by: editor
~~~

OHF · Метаданные ENA от 22.12.2026 в ena.tsv. Для 16 запусков мокриц указаны 11 WGS и 5 RNA-Seq. Семнадцатый запуск — штрихкод смешанной пробы. Для ERR15350389 и ERR15350390 указан один образец SAMEA115928910. Число запусков не определяет число независимых особей. Все 24 ссылки сохранены в data-links.tsv.
