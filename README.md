# TRAMT · Aligned Terminology Examples and Translation Benchmark

This repository contains the texts used to study how terminology examples affect machine translation from Chinese into Russian and English. It pairs a dictionary of 395 entries with 291 sets of short and long trilingual examples. A separate benchmark contains 198 Chinese source segments and their English and Russian reference translations.

[Browse the term table](data/terms.tsv) · [Download the full corpus](https://github.com/yazhan123456/tramt-terminology-corpus-full/archive/refs/heads/main.zip) · [View the project overview and reproducibility index](https://github.com/yazhan123456/tramt-terminology-corpus)

## Exploring one entry

The entry for *coordinated regional development strategy* (`ramt:0142`) links to the context record `third_plenum_20th_2024:regional`. Its short example shows how the term fits into a phrase about implementing a strategy.

| Language | Short example as recorded |
| --- | --- |
| Chinese | 完善实施区域协调发展战略机制 |
| English | improve mechanisms for implementing the coordinated regional development strategy |
| Russian | совершенствовать механизмы реализации стратегии согласованного развития регионов |

In Russian, *реализации стратегии* shows the grammatical form of “strategy” after “implementation.” The long example in the same record gives the surrounding passage. Both examples can be retrieved with the same context ID.

## Data files

| File | Contents | How to use it |
| --- | --- | --- |
| [terms.tsv](data/terms.tsv) | Chinese, English and Russian term forms, entry types, context IDs and usage notes where available | Search by expression or stable term ID. Several entries can share an example. |
| [contexts.jsonl](data/contexts.jsonl) | Short and long texts for each of the 291 contexts, in all three languages | Join to the term table using `context_id`. Each line is one JSON record with `short` and `long` fields keyed by `zh`, `en` and `ru`. |
| [segments.jsonl](data/segments.jsonl) | 198 Chinese source segments with English and Russian reference translations | Use `segment_id` to identify the same source segment across experimental conditions. |
| [sources.json](data/sources.json) | Titles, dates, available publication links and edition checksums for the 13 source documents | Follow `doc_id` from an entry or test segment to its source. |

## Experimental scope

Eleven documents supplied the terminology examples. Two other reports supplied the evaluation segments: the report to the 20th National Congress of the Communist Party of China (130 segments) and the 2026 Report on the Work of the Government (68 segments). In the four-model, five-condition comparison, 172 segments entered the common sample for BLEU, chrF and TER. Of those, 158 also entered the COMET comparison. The `score_set` field records this eligibility.

The term table preserves the forms recorded in the study, including Russian inflection. It distinguishes 353 source-form entries from 42 editorially normalized entries or templates. Twenty entries carry an additional scope instruction. Source documents and published translations retain their respective rights.
