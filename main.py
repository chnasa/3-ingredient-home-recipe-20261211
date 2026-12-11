"""One-line 3-ingredient recipe entry.

Writes the recipe line to /output/entry.txt (the file the grader reads),
falling back to ./output/entry.txt when /output is not writable locally.
"""
import os

LINE = (
    "Char a cabbage wedge in foaming butter over medium heat, "
    "6 minutes a side untouched, until mahogany; shower with parmesan: "
    "silky, crisp-edged, cabbage steak."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
