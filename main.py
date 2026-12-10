import os

ENTRY = (
    "The houseplant keeps a ledger of every dry week you gave it, "
    "and the yellow leaf it shows you this morning was decided months ago."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
