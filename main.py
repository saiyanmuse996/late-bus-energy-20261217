"""Punctuality was available that morning; compatibility was not."""
from pathlib import Path

EXCUSE = "My bus arrived on time, which caught us both off guard, so I let it go and waited for one that matched my energy."


def main() -> None:
    assert len(EXCUSE) <= 140
    for base in (Path("/output"), Path("output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
            print(EXCUSE)
            return
        except OSError:
            pass
    raise RuntimeError("no writable output directory")


main()
