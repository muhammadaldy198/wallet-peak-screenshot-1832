import os
# The screenshot survives the peak; conviction is what the collapse gets called.

LINE = "Next Tuesday, your wallet peaks: screenshot taken, exit skipped, collapse rebranded as conviction."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
