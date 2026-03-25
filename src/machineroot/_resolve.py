import json
import os
import pathlib

from ._exceptions import MachineRootNotFoundError


kFILENAME = "machine-root.json"


def locate():
    # 1. MACHINE_ROOT environment variable
    env = os.environ.get("MACHINE_ROOT")
    if env:
        p = pathlib.Path(env)
        if p.exists():
            return p

    # 2. Current working directory
    p = pathlib.Path.cwd() / kFILENAME
    if p.exists():
        return p

    # 3. User home directory
    p = pathlib.Path.home() / kFILENAME
    if p.exists():
        return p

    # 4. Machine-level
    if os.name == "nt":
        p = pathlib.Path("C:/") / kFILENAME
    else:
        p = pathlib.Path("/etc") / kFILENAME
    if p.exists():
        return p

    raise MachineRootNotFoundError("No machine-root.json file could be found.")


def read_registry():
    p = locate()
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f), p


def write_registry(data, path):
    tmp = pathlib.Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    tmp.replace(path)
