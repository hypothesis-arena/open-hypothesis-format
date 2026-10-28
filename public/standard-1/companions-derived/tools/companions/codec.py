"""Bounded, exact JSON and raw-token pointers for ohf-companion-json/1."""
from dataclasses import dataclass
from decimal import Decimal
import hashlib
import json
import re

from .errors import ContractError, require

BYTE_CAP = 1048576
DEPTH_CAP = 32
NODE_CAP = 20000
MEMBER_CAP = 1000
STRING_CAP = 65536
NUMBER = re.compile(r'-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?')


def raw_digest(raw):
    require(type(raw) is bytes, 'COMPANION_BYTES')
    return 'sha256:' + hashlib.sha256(raw).hexdigest()


def escape_pointer(token):
    return token.replace('~', '~0').replace('/', '~1')


def decimal_text(value):
    require(value.is_finite(), 'COMPANION_NUMBER', detail='nonfinite decimal')
    sign, digits, exponent = value.as_tuple()
    require(len(digits) <= 128, 'COMPANION_NUMBER', detail='coefficient limit')
    if not value:
        return ('-' if sign else '') + '0.0e0'
    scientific = len(digits) + exponent - 1
    require(-100 <= scientific <= 100, 'COMPANION_NUMBER', detail='normalized exponent limit')
    coefficient = ''.join(map(str, digits)).rstrip('0')
    # Canonical output itself must fit the accepted input domain.
    fraction = coefficient[1:] or '0'
    require(1 + len(fraction) <= 128, 'COMPANION_NUMBER')
    return ('-' if sign else '') + coefficient[0] + '.' + fraction + 'e' + str(scientific)


def number(token):
    require(len(token) <= 256, 'COMPANION_NUMBER')
    if '.' not in token and 'e' not in token.lower():
        require(len(token.lstrip('-')) <= 128, 'COMPANION_NUMBER')
        return int(token)
    coefficient, *exponent = re.split('[eE]', token)
    require(sum(c.isdigit() for c in coefficient) <= 128,
            'COMPANION_NUMBER', detail='written coefficient limit')
    require(not exponent or (len(exponent[0].lstrip('+-')) <= 3
                            and abs(int(exponent[0])) <= 100), 'COMPANION_NUMBER')
    value = Decimal(token)
    decimal_text(value)
    return value


def _string_size(value):
    encoded, output = 0, 2
    for c in value:
        n = ord(c)
        require(not 0xD800 <= n <= 0xDFFF, 'COMPANION_TEXT', detail='lone surrogate')
        width = 1 if n < 128 else 2 if n < 2048 else 3 if n < 65536 else 4
        encoded += width
        output += 2 if c in '\"\\\b\t\n\f\r' else 6 if n < 32 else width
        require(encoded <= STRING_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='UTF-8 string/key')
    return output


def canonical(value):
    """Preflight every occurrence before allocating serialized output; floats refuse."""
    nodes, active = 0, set()

    def measure(v, depth):
        nonlocal nodes
        nodes += 1
        require(depth <= DEPTH_CAP and nodes <= NODE_CAP, 'COMPANION_LIMIT_EXCEEDED')
        t = type(v)
        if t is str:
            return _string_size(v)
        if v is None:
            return 4
        if t is bool:
            return 4 if v else 5
        if t is int:
            require(v.bit_length() <= 426, 'COMPANION_NUMBER')
            s = str(v)
            require(len(s.lstrip('-')) <= 128, 'COMPANION_NUMBER')
            return len(s)
        if t is Decimal:
            return len(decimal_text(v))
        require(t in (dict, list), 'COMPANION_TYPE', detail='lossless JSON values required')
        require(id(v) not in active, 'COMPANION_CYCLE')
        require(len(v) <= MEMBER_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='container members')
        active.add(id(v))
        size = 2
        for index, item in enumerate(v.items() if t is dict else v):
            if index:
                size += 1
            if t is dict:
                k, child = item
                require(type(k) is str, 'COMPANION_TYPE', detail='object keys are strings')
                size += measure(k, depth + 1) + 1 + measure(child, depth + 1)
            else:
                size += measure(item, depth + 1)
            require(size <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='encoded bytes')
        active.remove(id(v))
        return size

    require(measure(value, 0) <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='encoded bytes')

    def emit(v):
        t = type(v)
        if t is dict:
            return '{' + ','.join(emit(k) + ':' + emit(v[k]) for k in sorted(v)) + '}'
        if t is list:
            return '[' + ','.join(emit(x) for x in v) + ']'
        if t is Decimal:
            return decimal_text(v)
        return json.dumps(v, ensure_ascii=False, allow_nan=False, separators=(',', ':'))

    return emit(value).encode('utf-8')


def digest(value):
    return raw_digest(canonical(value))


@dataclass
class Document:
    raw: bytes
    value: object
    spans: dict

    def token(self, pointer):
        require(type(pointer) is str and pointer in self.spans,
                'COMPANION_POINTER', str(pointer), 'pointer does not resolve')
        start, end = self.spans[pointer]
        return self.raw[start:end]

    def resolve(self, pointer):
        self.token(pointer)
        value = self.value
        for token in pointer.split('/')[1:] if pointer else []:
            token = token.replace('~1', '/').replace('~0', '~')
            value = value[int(token)] if type(value) is list else value[token]
        return value


def parse(raw):
    """Construct a bounded tree; retain exact raw JSON token spans by RFC6901."""
    require(type(raw) is bytes, 'COMPANION_BYTES')
    require(len(raw) <= BYTE_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='input bytes')
    try:
        source = raw.decode('utf-8')
    except UnicodeError as error:
        raise ContractError('COMPANION_TEXT', detail='invalid UTF-8') from error
    pos, nodes, spans = 0, 0, {}

    def space():
        nonlocal pos
        while pos < len(source) and source[pos] in ' \t\r\n':
            pos += 1

    def node(depth):
        nonlocal nodes
        nodes += 1
        require(depth <= DEPTH_CAP and nodes <= NODE_CAP, 'COMPANION_LIMIT_EXCEEDED')

    def string():
        nonlocal pos
        start = pos
        pos += 1
        size = 0
        while pos < len(source):
            c = source[pos]
            pos += 1
            if c == '"':
                try:
                    result = json.loads(source[start:pos])
                except (ValueError, UnicodeError) as error:
                    raise ContractError('COMPANION_JSON', detail='invalid string') from error
                _string_size(result)
                return result
            require(ord(c) >= 32, 'COMPANION_JSON', detail='unescaped control')
            if c == '\\':
                require(pos < len(source), 'COMPANION_JSON')
                esc = source[pos]
                pos += 1
                require(esc in '"\\/bfnrtu', 'COMPANION_JSON', detail='invalid escape')
                if esc == 'u':
                    h = source[pos:pos + 4]
                    require(len(h) == 4 and all(x in '0123456789abcdefABCDEF' for x in h),
                            'COMPANION_JSON', detail='invalid unicode escape')
                    pos += 4
                    n = int(h, 16)
                    # Count UTF-8 bytes conservatively here; exact decoded count below.
                    if 0xD800 <= n <= 0xDBFF:
                        tail = source[pos:pos + 6]
                        require(len(tail) == 6 and tail[:2] == '\\u'
                                and all(x in '0123456789abcdefABCDEF' for x in tail[2:])
                                and 0xDC00 <= int(tail[2:], 16) <= 0xDFFF,
                                'COMPANION_TEXT', detail='lone surrogate')
                        pos += 6
                        size += 4
                    else:
                        require(not 0xDC00 <= n <= 0xDFFF, 'COMPANION_TEXT')
                        size += 1 if n < 128 else 2 if n < 2048 else 3
                else:
                    size += 1
            else:
                size += 1 if ord(c) < 128 else 2 if ord(c) < 2048 else 3 if ord(c) < 65536 else 4
            require(size <= STRING_CAP, 'COMPANION_LIMIT_EXCEEDED', detail='UTF-8 string/key')
        raise ContractError('COMPANION_JSON', detail='unterminated string')

    def value(depth, pointer):
        nonlocal pos
        node(depth)
        space()
        require(pos < len(source), 'COMPANION_JSON', pointer, 'missing value')
        start, c = pos, source[pos]
        if c == '"':
            result = string()
        elif c in '[{':
            pos += 1
            result = [] if c == '[' else {}
            close = ']' if c == '[' else '}'
            space()
            if pos < len(source) and source[pos] == close:
                pos += 1
            else:
                while True:
                    require(len(result) < MEMBER_CAP, 'COMPANION_LIMIT_EXCEEDED')
                    if c == '{':
                        node(depth + 1)
                        space()
                        require(pos < len(source) and source[pos] == '"', 'COMPANION_JSON')
                        key = string()
                        require(key not in result, 'COMPANION_DUPLICATE_KEY', pointer)
                        space()
                        require(pos < len(source) and source[pos] == ':', 'COMPANION_JSON')
                        pos += 1
                        result[key] = value(depth + 1, pointer + '/' + escape_pointer(key))
                    else:
                        result.append(value(depth + 1, pointer + '/' + str(len(result))))
                    space()
                    require(pos < len(source), 'COMPANION_JSON')
                    separator = source[pos]
                    pos += 1
                    if separator == close:
                        break
                    require(separator == ',', 'COMPANION_JSON')
        else:
            match = NUMBER.match(source, pos)
            if match:
                result = number(match.group())
                pos = match.end()
            else:
                found = False
                for literal, candidate in (('null', None), ('true', True), ('false', False)):
                    if source.startswith(literal, pos):
                        pos += len(literal)
                        result, found = candidate, True
                        break
                require(found, 'COMPANION_JSON', pointer, 'invalid scalar')
        spans[pointer] = (start, pos)
        return result

    result = value(0, '')
    space()
    require(pos == len(source), 'COMPANION_JSON', detail='trailing input')
    # Translate only needed character positions in one pass, including multibyte text.
    offsets, needed, offset = {}, {x for pair in spans.values() for x in pair}, 0
    for index, c in enumerate(source):
        if index in needed:
            offsets[index] = offset
        n = ord(c)
        offset += 1 if n < 128 else 2 if n < 2048 else 3 if n < 65536 else 4
    offsets[len(source)] = offset
    return Document(raw, result, {p: (offsets[a], offsets[b]) for p, (a, b) in spans.items()})


def loads(raw):
    return parse(raw).value
