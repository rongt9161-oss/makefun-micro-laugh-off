import os

# Entry for make.fun: The One-Line Laugh-Off.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "My therapist says I should stop bottling up my feelings, which is awkward, because my feelings are the only thing in my fridge with any resale value."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
