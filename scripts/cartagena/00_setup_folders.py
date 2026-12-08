"""Step 0 – Create the MVA folder tree: MVA/<ISO3>/<City>/<Stage>/<Dimension>.

Run from the QGIS Python console:  exec(open(r'<repo>/scripts/00_setup_folders.py').read())
or from a terminal:                 python scripts/00_setup_folders.py
Idempotent: existing folders are left untouched.
"""
import sys
from pathlib import Path

try:
    HERE = Path(__file__).resolve().parents[1]
except NameError:  # QGIS console exec()
    HERE = Path.cwd() / "scripts"   # run from the repository root
sys.path.insert(0, str(HERE))
from common.mva_config import city_root, load_config  # noqa: E402


def main(city: str = "cartagena") -> None:
    cfg = load_config(city)
    root = city_root(cfg)
    created = 0
    for stage in cfg["stages"]:
        for dim in cfg["dimensions"]:
            d = root / stage / dim
            if not d.exists():
                d.mkdir(parents=True)
                created += 1
    print(f"{root}: {created} folders created")


if __name__ == "__main__" or "qgis" in sys.modules:
    main(sys.argv[1] if len(sys.argv) > 1 and __name__ == "__main__" else "cartagena")
