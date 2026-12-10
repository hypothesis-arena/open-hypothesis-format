"""Validate each OHF card with the schema selected by its format."""
import argparse
from pathlib import Path
import sys

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from strict_json import load
from validate import DEFAULT_SCHEMA, ROOT, pointer, validation_errors

SCHEMA_15 = ROOT / 'schema/hypothesis-1.5.schema.json'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--schema', type=Path, help='override the schema selected by the card format')
    parser.add_argument('documents', type=Path, nargs='+')
    args = parser.parse_args()
    schemas = {}
    if args.schema is not None:
        try:
            schemas[args.schema] = load(args.schema)
            Draft202012Validator.check_schema(schemas[args.schema])
        except (OSError, ValueError, SchemaError) as error:
            print(f'{args.schema}: invalid schema: {error}', file=sys.stderr)
            return 2
    failed = False
    for path in args.documents:
        try:
            document = load(path)
        except (OSError, ValueError) as error:
            print(f'{path}: {error}', file=sys.stderr)
            failed = True
            continue
        is_15 = isinstance(document, dict) and document.get('standard_version') == '1.5'
        schema_path = args.schema or (SCHEMA_15 if is_15 else DEFAULT_SCHEMA)
        try:
            if schema_path not in schemas:
                schemas[schema_path] = load(schema_path)
            errors = validation_errors(schemas[schema_path], document)
        except (OSError, ValueError, SchemaError) as error:
            print(f'{schema_path}: invalid schema: {error}', file=sys.stderr)
            return 2
        for error in errors:
            print(f'{path}:{pointer(error)}: {error.message}', file=sys.stderr)
        if not errors:
            print(f'{path}: OK')
        failed |= bool(errors)
    return int(failed)


if __name__ == '__main__':
    raise SystemExit(main())
