"""Serve the prebuilt Reflex app (frontend + backend) on a single port.

`reflex run --env prod` recompiles and rebuilds the frontend on every start,
which exceeds the container's memory limit. The build step runs
`reflex export --frontend-only --no-zip` instead, and this script only starts
the backend, which also serves the already-built frontend from .web/build/client.
"""

import os
import sys
from pathlib import Path

from reflex.utils import exec as reflex_exec
from reflex_base import constants
from reflex_base.config import get_config

# Reflex sets this itself when it is not running the compile step.
os.environ["REFLEX_SKIP_COMPILE"] = "true"


def main() -> None:
    port = int(os.environ.get("PORT", "3000"))
    static_dir = Path(".web") / constants.Dirs.STATIC
    if not (static_dir / "index.html").exists() and not any(static_dir.glob("*.html")):
        sys.exit(f"Prebuilt frontend not found in {static_dir}; run the build step first.")

    config = get_config()
    config._set_persistent(frontend_port=port, backend_port=port)
    reflex_exec.run_backend_prod(
        "0.0.0.0", port, config.loglevel.subprocess_level(), True
    )


if __name__ == "__main__":
    main()
