import os
from pathlib import Path

ENTRY = (
    "Put 2T miso, 1T soy, 1t sesame oil, chilli crisp in warm bowl "
    "(never boil miso); simmer 500ml dashi with garlic, shiitake 10 min, "
    "cook 120g fresh ramen 90s, pour in, top 6\u00bd-min egg, scallion, nori."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
