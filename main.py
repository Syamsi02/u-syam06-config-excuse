"""One-line excuse for a 400-line config file that prints hello world."""

import os

ENTRY = (
    "The print statement was one line; the other 399 are me apologizing "
    "to it in YAML — retries, feature flags, and a rollback plan in case "
    "'Hello, World' hurts someone's feelings."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
