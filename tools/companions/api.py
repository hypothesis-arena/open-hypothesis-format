"""Explicit-input companion checking with separate checker-source identity."""
from pathlib import Path

from . import coverage, execution, quantities, dependence, research
from .codec import canonical, digest, loads, raw_digest
from .envelope import PROFILE, PROFILES, validate
from .errors import require


def implementation_source():
    """Portable source identity, separately from policy and card/target identities."""
    from .retention import read_regular
    root = Path(__file__).resolve().parents[2]
    paths = ['tools/check_companions.py'] + ['tools/companions/' + name + '.py' for name in (
        '__init__', 'api', 'bindings', 'codec', 'context', 'coverage', 'execution', 'quantities', 'dependence', 'research', 'envelope', 'errors', 'retention')]
    files = {path: raw_digest(read_regular(root / path)) for path in paths}
    return {'sha256': digest(files), 'files': files}


def evaluate(envelope_bytes, artifact_bytes, context, *, required_profile, require_retention=False):
    require(type(required_profile) is str and required_profile in PROFILES, 'COMPANION_PROFILE_UNSUPPORTED', str(required_profile))
    envelope, artifacts, documents, bindings = validate(envelope_bytes, artifact_bytes, context)
    require(any(c['profile'] == required_profile for c in envelope['components']), 'REQUESTED_COMPANION_MISSING')
    missing = sorted(k for k, r in artifacts.items() if r['retention'] == 'reference_only')
    require(not require_retention or not missing, 'COMPANION_RETENTION_INCOMPLETE')
    results = [({PROFILE: coverage, execution.PROFILE: execution, quantities.PROFILE: quantities, dependence.PROFILE: dependence, research.PROFILE: research}[c['profile']]).evaluate(c, documents, bindings, artifacts, artifact_bytes, context)
               for c in envelope['components']]
    report = {'format': 'ohf-companion-report/1', 'envelope_sha256': digest(envelope),
              'validation_context': context.identity, 'required_profile': required_profile,
              'implementation_source': implementation_source(),
              'retention': {'status': 'INCOMPLETE' if missing else 'RETAINED',
                            'reference_only': missing}, 'components': results}
    # report_id hashes this payload, excluding the report_id member itself.
    report['report_id'] = digest(report)
    canonical(report)
    return report


def verify_report(report_bytes, envelope_bytes, artifact_bytes, context, *, required_profile):
    expected = evaluate(envelope_bytes, artifact_bytes, context, required_profile=required_profile)
    require(canonical(loads(report_bytes)) == canonical(expected), 'STALE_DIAGNOSTIC')
    return True


def source_bytes(report_bytes, envelope_bytes, artifact_bytes, context, *, required_profile, artifact_id):
    verify_report(report_bytes, envelope_bytes, artifact_bytes, context, required_profile=required_profile)
    require(type(artifact_id) is str and artifact_id in artifact_bytes, 'COMPANION_ARTIFACT_REQUIRED')
    return artifact_bytes[artifact_id]


def assert_execution_continuation(previous_bytes, previous_artifacts, current_bytes, current_artifacts, context):
    """Validate both snapshots, then preserve their exact association and prior history."""
    old, *_ = validate(previous_bytes, previous_artifacts, context)
    new, *_ = validate(current_bytes, current_artifacts, context)
    for wire, artifacts in ((previous_bytes, previous_artifacts), (current_bytes, current_artifacts)):
        evaluate(wire, artifacts, context, required_profile=execution.PROFILE)
    for field in ('artifacts', 'bindings'):
        require(canonical(new[field][:len(old[field])]) == canonical(old[field]), 'COMPANION_CONTINUATION', field)
    require(len(new['components']) >= len(old['components']), 'COMPANION_CONTINUATION')
    for before, after in zip(old['components'], new['components']):
        if before['profile'] == execution.PROFILE:
            require(canonical({k:v for k,v in before.items() if k != 'payload'}) ==
                    canonical({k:v for k,v in after.items() if k != 'payload'}), 'COMPANION_CONTINUATION')
            execution.assert_append_only(before['payload'], after['payload'])
        else:
            require(canonical(before) == canonical(after), 'COMPANION_CONTINUATION')
    return True
