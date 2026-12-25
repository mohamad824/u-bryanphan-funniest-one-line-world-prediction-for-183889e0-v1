import os

ENTRY = "In 2030, your dentist will auto-bill each molar a $9.99 monthly subscription, and the cancellation fee will cost more than one whole root canal."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
