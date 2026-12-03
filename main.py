from pathlib import Path


LABEL = "WARNING: Will press harder on the remote to help the dying batteries."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    # The entry file contains only the label; the newline is the file terminator.
    (output / "entry.txt").write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
