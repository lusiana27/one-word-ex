import os

# One Word From Your Ex: the ex's single word for you.
# "walkingredflag" — self-aware, visual, unmistakably deliberate:
# not a template left blank, but the joke itself.
ENTRY = "walkingredflag"

assert ENTRY.strip() == ENTRY and len(ENTRY.split()) == 1

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
