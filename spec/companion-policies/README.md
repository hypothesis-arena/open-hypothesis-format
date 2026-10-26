# Companion policy registry

`context-1.json` selects immutable validation-source bytes and exact component
policy files. `applicability-1.json` specifies the bounded 16-path documentary
coverage policy. `execution-1.json` specifies the seven-unit execution-observation policy. The opt-in companion checker verifies both registries before
using their contents. Its entrypoint and wire contract are described in
[Companion documents](../companions.md).

Only explicitly listed component contracts are available. An applicability row,
quantity annotation and dependence-scope declaration retain their distinct
roles and denominators; the common binding index does not merge them.
