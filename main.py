import os

ENTRY = "Mr. Doyle's peacock spent 17 minutes wooing my Corolla, tail raised. I sat inside and let him finish. He'd earned it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
