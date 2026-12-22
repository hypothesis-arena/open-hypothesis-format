# OHF 2.1.0

- A dataset can have a public HTTP(S) URL separate from its description.
  The catalogue links the dataset ID and preserves the version and description.
- The HTML reader groups blocks by their explicit targets, shows reported
  gaps and revision notes, and accepts a digest-bound audit with `render --audit`.
- The [woodlice example](examples/2.1/woodlice/woodlice.md) includes an
  [editorial review](examples/2.1/woodlice/REVIEW.md) and 24 archive links.
- The reader still validates 2.0 cards against the original schema. See
  [version handling](SPEC-2.1.md#versions) and [2.0 notes](CHANGELOG-2.0.md).
