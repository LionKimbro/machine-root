class MachineRootError(Exception):
    pass


class MachineRootNotFoundError(MachineRootError):
    pass


class MachineRootKeyError(MachineRootError, KeyError):
    pass
