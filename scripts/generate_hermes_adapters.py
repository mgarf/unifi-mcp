#!/usr/bin/env python3
"""Generate optional Hermes portable packages from the existing UniFi bundle pins."""

from __future__ import annotations

import argparse
from pathlib import Path

from plugin_versions import write_hermes_adapters


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    for path in write_hermes_adapters(args.root):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
