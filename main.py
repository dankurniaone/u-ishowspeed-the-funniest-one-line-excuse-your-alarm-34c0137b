import os

LINE = (
    "Sorry, Ben. All month you've snoozed me muttering "
    "'five more minutes.' This morning I muttered it to myself, "
    "in your voice, and believed me."
)


def output_paths():
    paths = ["/output/entry.txt", os.path.join("output", "entry.txt")]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.insert(0, os.path.join(out_dir, "entry.txt"))
    return paths


def write_entry():
    assert 1 <= len(LINE) <= 160
    targets = output_paths()
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    write_entry()
