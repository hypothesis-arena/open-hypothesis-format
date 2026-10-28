"""Structured errors for expected companion refusals."""


class ContractError(ValueError):
    def __init__(self, code, address='', detail=''):
        self.code, self.address, self.detail = code, address, detail
        super().__init__(f'{code} at {address or "/"}: {detail}')

    def record(self):
        return {'code': self.code, 'address': self.address, 'detail': self.detail}


def require(condition, code, address='', detail=''):
    if not condition:
        raise ContractError(code, address, detail)


def exact(value, keys, address=''):
    require(type(value) is dict and set(value) == set(keys.split()),
            'COMPANION_SHAPE', address, 'missing or extra members')


def text(value):
    return type(value) is str and bool(value.strip())
