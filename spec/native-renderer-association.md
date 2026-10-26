# Native relational renderer association

The [association manifest](renderer-profile-associations/native-relational-1.json) selects an extractor implementation of [the native relational profile](native-renderer-profile.md). It names the exact extractor commit, tree and rules hash, the normative standard base and dependency hashes, and the selector for `ohf-native-relational@1`, epoch 2. The target API is `ohf-target-projection/1`; the native binding is `ohf-native-checker-binding/1`.

## Paired check

The `native-profile-pair` CI job checks the current standard pull-request head or main-push commit together with the manifest's exact extractor commit. Before importing producer code it verifies both checkout identities, repository origins, tracked files, normative dependency bytes, selector definition digest and extractor rules. The standard base identifies normative bytes; the result records the actual tested standard head and tree separately. Changing CI or association documentation does not create a new normative schema epoch.

The job installs the extractor's pinned validation environment and runs its `scripts/tests/native_profile_ci_driver.py` batches serially: driver, schema-context, proofs-history, types-loader, epoch2, io and scenario. Each batch receives the verified pair and expected rules hash. The scenario invokes `native_profile.validate_files` → `validate_bundle` on one invented local source with an injected fake checker. It validates the full schema, selected profile, source and item bindings, frozen input/result proofs and export. The bare reader must refuse exactly the four native complete encodings: direction, indirectness, sample size and endpoint kind.

The preflight writes `pair-ci/heads.json` and `association.json`. Each batch writes its own admission, exact source pins and results, and prints the pair, refusals, guard results and scenario summary to the job log. Existing output is never reset. Missing checkout access, changed pins, a capacity refusal or a failed batch prevents a successful paired job. The existing standard checks also remain required.

## Interpreting a result

A result binds the actual standard and extractor commits and trees plus the rules, selector, schema and API pins. A result from another pair does not transfer. Repository-wide checks in both repositories and review of the exact pair accompany the paired result. When the extractor merge commit replaces the candidate pin, the manifest and workflow pins are updated together and checked again; final main-push results name the merged pair.

Validation checks structure and bindings; it does not assess scientific content.
