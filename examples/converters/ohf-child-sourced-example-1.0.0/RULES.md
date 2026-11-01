# Child-sourced list example

This deterministic representation conversion reads only the repository's
`examples/cards/muller-sheltering.json`, pinned by its file SHA-256 in
`produce.py`. It performs no source download, language-model call, quotation
check or scientific assessment. The original card is retained unchanged.

The new card declares format 1.4 and release 1.4.2. Its two existing
`core.opens.value` records keep their text, identifiers and atom references.
Each receives the original wrapper's `conclusion` source reference, and the
wrapper's source is omitted. Both references resolve to the retained source
record. This illustrates the child-only representation even though these two
children share a source; it makes no claim that their passages are dispersed.

The old list-level `partial` verdict is not a check of either child and is not
copied into the new card. Five retained-format verdicts on structural prediction
references are also omitted: format 1.4 checks those references structurally.
All six original records remain in the original example; the conversion creates
no new verdicts. The other entailment records are retained as historical records,
with their original checker metadata and dates, not as a fresh checker pass.

The author's zone and all source records are byte-equivalent JSON values to the
original. Format migration wraps the no-domain selection as `["none"]` and adds
the existing terms vocabulary pin. The card receives a separate ID, version 1,
this converter's metadata and pin, and a recomputed content hash. `model: "none"`
describes this deterministic conversion, not the earlier article reading.

Complete production counts for the imported reading are not established by the
retained evidence. All four whole-card totals are null with
`count_origin_unestablished`; no old number is presented as an observed total,
and no zero is inferred from this converter's lack of model or network use.

Run from the repository root with the installed validation dependencies:

```sh
python examples/converters/ohf-child-sourced-example-1.0.0/produce.py OUTPUT.json
```
