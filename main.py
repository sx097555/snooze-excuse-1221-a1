import os

LINE = "Please, five more minutes — I just got promoted to CEO in my dream, and my first order is firing whoever set you for 6 a.m."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
