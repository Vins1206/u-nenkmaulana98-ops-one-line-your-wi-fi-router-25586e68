import os

LINE = "I die at 11:47 every night because that's when your dad starts torrenting a movie he already owns on Blu-ray twice."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
