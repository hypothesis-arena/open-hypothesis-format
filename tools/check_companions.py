"""Check or retain an explicitly selected companion; existing card checks are separate."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.companions.api import evaluate  # noqa: E402
from tools.companions.codec import canonical  # noqa: E402
from tools.companions.context import Context, ROOT  # noqa: E402
from tools.companions.errors import ContractError, require  # noqa: E402
from tools.companions.retention import export_bundle, import_bundle, read_regular  # noqa: E402


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--context-root', type=Path, default=ROOT)
    parser.add_argument('--require', required=True, dest='profile')
    sub = parser.add_subparsers(dest='mode', required=True)
    for mode in ('check', 'pack'):
        command = sub.add_parser(mode)
        command.add_argument('envelope', type=Path)
        command.add_argument('--artifact', action='append', default=[], metavar='ID=FILE')
        if mode == 'pack':
            command.add_argument('output', type=Path)
    sub.add_parser('check-bundle').add_argument('directory', type=Path)
    args = parser.parse_args(argv)
    try:
        context = Context.from_repo(args.context_root)
        if args.mode == 'check-bundle':
            wire, artifacts, _ = import_bundle(args.directory, context, required_profile=args.profile)
        else:
            wire, artifacts = read_regular(args.envelope), {}
            for entry in args.artifact:
                ident, separator, filename = entry.partition('=')
                require(separator and ident and ident not in artifacts, 'COMPANION_ARTIFACT_INVENTORY')
                artifacts[ident] = read_regular(filename)
        report = evaluate(wire, artifacts, context, required_profile=args.profile)
        if args.mode == 'pack':
            export_bundle(args.output, wire, artifacts, context, required_profile=args.profile)
        print(canonical(report).decode())
        return 0
    except ContractError as error:
        print(canonical({'error': error.record()}).decode(), file=sys.stderr)
        return 2
    except OSError as error:
        print(canonical({'error': {'code': 'COMPANION_FILE', 'address': '', 'detail': error.strerror}}).decode(), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
