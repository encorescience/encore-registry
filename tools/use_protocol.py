"""Put the protocol's tools on the import path, for the registry's own tools that use them (datasets, paper_records).

The protocol is, in order:

1. laid over this checkout by tools/protocol.sh, beside this file;
2. the clone of encore-protocol that ENCORE_PROTOCOL names, as it is;
3. the copy installed with the encore-science package, at the version protocol.lock names:
   pip install "encore-science @ git+https://github.com/encorescience/encore-protocol@$(cat protocol.lock)"

The protocol's tools read the records of the registry that ENCORE_REGISTRY names (encore-protocol's tools/roots.py),
which this sets to this checkout when it is not set.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTRY = HERE.parent


def protocol_tools() -> Path:
    if (HERE / "datasets.py").is_file():
        return HERE
    named = os.environ.get("ENCORE_PROTOCOL")
    if named:
        tools = Path(named).expanduser().resolve() / "tools"
        if not tools.is_dir():
            raise SystemExit(f"ENCORE_PROTOCOL names {tools.parent}, which holds no tools/.")
        return tools
    spec = importlib.util.find_spec("encore_science")
    if spec and spec.origin:
        tools = Path(spec.origin).parent / "protocol" / "tools"
        if tools.is_dir():
            return tools
    lock = (REGISTRY / "protocol.lock").read_text().strip()
    raise SystemExit("The protocol is not laid over this checkout (tools/protocol.sh) and not installed: "
                     f'pip install "encore-science @ git+https://github.com/encorescience/encore-protocol@{lock}"')


os.environ.setdefault("ENCORE_REGISTRY", str(REGISTRY))
TOOLS = protocol_tools()
PROTOCOL = TOOLS.parent   # the protocol's docs/, schemas/ and tools/
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))
