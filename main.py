"""Write one short excuse for being late to the entry file."""

import os

ENTRY = (
    "Sorry I'm late: my three-year-old put both my work shoes on the dog, "
    "then insisted he was the one who had to go to work."
)


def write_entry() -> str:
    if not 1 <= len(ENTRY) <= 140 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1 to 140 characters")
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            return path
        except OSError as error:
            last_error = error
    raise OSError("could not write the entry file") from last_error


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
