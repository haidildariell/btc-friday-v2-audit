import os

ENTRY = (
    "BTC $51,970 Friday, Dec 18: Deribit weekly expiry pins price near "
    "$52,000 max pain, with long-gamma dealers selling rallies and buying dips."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
