# Companion policy registry

`context-1.json` selects immutable validation-source bytes and exact component
policy files. `applicability-1.json` specifies the bounded 16-path documentary
coverage policy, `execution-1.json` the seven-unit execution-observation policy,
`quantity-1.json` the six-path quantity-annotation policy, and
`data-dependence-1.json` the scoped data-use dependence policy. The opt-in checker
verifies the selected context and policy bytes before using their contents.
The entrypoint and wire contract are described in [Companion documents](../companions.md).

Only explicitly listed component contracts are available. Applicability,
execution, quantity and data-use components keep their separate results and denominators;
the common binding index does not merge them. Domain/intervention selection is not available through this registry.
