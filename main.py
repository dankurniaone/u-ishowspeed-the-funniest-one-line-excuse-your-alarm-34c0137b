import os

LINE = (
    "Sorry, I hit snooze on myself nine times, each time whispering "
    "'five more minutes' in your voice so it felt like your idea."
)


def write_line():
    assert len(LINE) <= 160 and "\n" not in LINE
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    write_line()
