import os

ENTRY = "Sir Prance-a-Lot, who only answers if his name is read like a royal announcement."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



