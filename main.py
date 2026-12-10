import os

TEXT = (
    "No rush on the water. I survived your holiday and your 'busy "
    "week' — I am basically a cactus with trust issues and a long memory."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
