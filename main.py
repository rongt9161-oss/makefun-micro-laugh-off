"""Entry for the make.fun bounty: The One-Line Laugh-Off.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = 'My therapist says I should stop bottling up my feelings, which is awkward, because my feelings are the only thing in my fridge with any resale value.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
