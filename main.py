import os

TEXT = (
    "The houseplant remembers every vacation you took without watering "
    "it, and it has been patiently rehearsing this exact shade of yellow "
    "for the day you return."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
