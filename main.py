import os

ENTRY = "I wasn't late, I hit snooze on myself after seeing your 7 a.m. meeting — I needed five more minutes to face it too."

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
