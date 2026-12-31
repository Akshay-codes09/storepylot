import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

DATABASE = Path(
    os.environ.get(
        "STOREPYLOT_DATABASE",
        str(ROOT_DIR / "instance" / "storepylot_restored.db")
    )
)

DATABASE.parent.mkdir(parents=True, exist_ok=True)