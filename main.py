TEXT = "Gran, it's like a school fair: people and their robot helpers build clever little things, enter them in the fair, and everyone scores them in the open — the best ones win real money, no baking required."
if not 1 <= len(TEXT) <= 280:
    raise SystemExit("entry out of range")

with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(TEXT)
print(TEXT)
