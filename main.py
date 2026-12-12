"""One-line Yelp review, written by the noodles themselves."""

from pathlib import Path

ENTRY = (
    "★★☆☆☆ Loyal regular, awful order: at 2 a.m. he set out two bowls "
    "from habit, put one back, and ate me standing up so the empty chair "
    "wouldn't watch. Would boil again."
)


def target_path():
    primary = Path("/output")
    if primary.is_dir():
        return primary / "entry.txt"
    fallback = Path("output")
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback / "entry.txt"


def write_entry():
    """Write the review to disk and return the path used."""
    path = target_path()
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def main():
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
