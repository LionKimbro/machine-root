import pathlib
import sys

import machineroot
from machineroot._exceptions import MachineRootError, MachineRootNotFoundError
from machineroot._resolve import kFILENAME, locate as _locate_path


kHELP = """\
machine-root — locate and manage the machine-root.json registry

USAGE
  machine-root <command> [arguments]

COMMANDS
  create
      Create an empty machine-root.json file in the user's home directory.
      Fails if the file already exists.

  get <key>
      Print the value associated with <key>.
      Fails if the registry file or key does not exist.

  set <key> <value>
      Set or update the value for <key>.
      Fails if the registry file does not exist.

  delete <key>
      Delete the entry for <key>.
      Fails if the registry file or key does not exist.

  keys
      List all keys in the registry.
      Fails if the registry file does not exist.

  locate
      Print the path to the active machine-root.json file.
      Fails if no registry file can be found.

  help
      Show this help message.

RESOLUTION ORDER
  1. MACHINE_ROOT environment variable
  2. ./machine-root.json
  3. ~/machine-root.json
  4. Machine-level file
     - Windows: C:/machine-root.json
     - Linux:   /etc/machine-root.json

EXAMPLES
  machine-root create
  machine-root set zoo.projects C:/lion/zoo/projects
  machine-root get zoo.projects
  machine-root keys
  machine-root locate

NOTES
  - The registry file must be created explicitly using 'machine-root create'.
  - All commands fail if the registry file is not found.
  - Keys are simple strings; values are typically filesystem paths.
"""


def run_create():
    path = pathlib.Path.home() / kFILENAME
    if path.exists():
        print(f"error: {path} already exists.", file=sys.stderr)
        sys.exit(1)
    import json
    tmp = pathlib.Path(str(path) + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({}, f, indent=2)
        f.write("\n")
    tmp.replace(path)
    print(f"Created {path}")


def run_get(key):
    print(machineroot.get(key))


def run_set(key, value):
    machineroot.set(key, value)


def run_delete(key):
    machineroot.delete(key)


def run_keys():
    for k in machineroot.keys():
        print(k)


def run_locate():
    print(machineroot.locate())


def run_help():
    print(kHELP, end="")


def main():
    args = sys.argv[1:]

    if not args or args[0] == "help":
        run_help()
        return

    cmd = args[0]

    try:
        if cmd == "create":
            run_create()
        elif cmd == "get":
            if len(args) < 2:
                print("error: get requires a key.", file=sys.stderr)
                sys.exit(1)
            run_get(args[1])
        elif cmd == "set":
            if len(args) < 3:
                print("error: set requires a key and a value.", file=sys.stderr)
                sys.exit(1)
            run_set(args[1], args[2])
        elif cmd == "delete":
            if len(args) < 2:
                print("error: delete requires a key.", file=sys.stderr)
                sys.exit(1)
            run_delete(args[1])
        elif cmd == "keys":
            run_keys()
        elif cmd == "locate":
            run_locate()
        else:
            print(f"error: unknown command '{cmd}'. Run 'machine-root help' for usage.", file=sys.stderr)
            sys.exit(1)
    except MachineRootError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
