import os

# Toddler food-touching law: peas that touched the mash have become mash.
ENTRY = "I'll eat the peas that didn't touch the mash, but the touched ones are mash now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
