"""Emit the deterministic BTC call for the make.fun round."""

import os
from pathlib import Path


CALL = "BTC sweeps $47,200, then a strong US spot ETF inflow session drives a reclaim of $48,213 and a close at $49,100 tomorrow; the call is dead on a one-hour close below $46,800."


def main() -> None:
    """Write the call to both required files and stdout."""
    repo_entry = Path(__file__).resolve().parent / "entry.txt"
    try:
        repo_entry.write_text(CALL + "\n", encoding="utf-8")
    except OSError:
        pass

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(CALL + "\n", encoding="utf-8")
    except OSError:
        pass

    print(CALL)


if __name__ == "__main__":
    main()
