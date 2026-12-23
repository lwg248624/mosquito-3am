import os

LINE = (
    "3 a.m., behind your left ear by the bedroom "
    "door: five stars, would bite that ankle again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()