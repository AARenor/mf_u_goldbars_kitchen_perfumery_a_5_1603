"""Write one short make.fun entry to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "This lives behind the plasters in the bathroom cabinet, forgotten for a month. Lavender 1.2, mandarin 2.0, blackcurrant 1.2, petitgrain 0.6, orange blossom 0.5, jasmine 0.5, musk 0.6, vanilla 0.5, cedar 0.5, ambergris 0.4 g, 32 g alcohol, patch test. Forgetting is the maceration."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        name = os.environ["OUTPUT_DIR"]
    else:
        name = "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
