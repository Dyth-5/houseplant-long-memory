import os

ENTRY = (
    "Your houseplant remembers every week you forgot to water it; "
    "the yellow leaf is just the oldest page of that diary, finally turned."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
