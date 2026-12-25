import os

EXCUSE = (
    "Christmas, 6:12 a.m.: my camera caught Grandma smuggling pie No. 2 "
    "into her handbag, so this wasn't the last. I ate it; her secret "
    "goes to recycling with me."
)


def main():
    assert 1 <= len(EXCUSE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
