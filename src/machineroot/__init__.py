from ._exceptions import MachineRootError, MachineRootNotFoundError, MachineRootKeyError
from ._resolve import locate as _locate_path, read_registry, write_registry


def locate():
    return str(_locate_path())


def get(key):
    data, _ = read_registry()
    if key not in data:
        raise MachineRootKeyError(key)
    return data[key]


def set(key, value):
    data, path = read_registry()
    data[key] = value
    write_registry(data, path)


def keys():
    data, _ = read_registry()
    return list(data.keys())


def delete(key):
    data, path = read_registry()
    if key not in data:
        raise MachineRootKeyError(key)
    del data[key]
    write_registry(data, path)
