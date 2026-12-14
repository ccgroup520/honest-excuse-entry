import os
from contextlib import suppress

line = "I missed it because I kept calling it 'nearly done' while avoiding the one awkward part, then spent the saved time polishing everything around it."
with suppress(OSError):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
print(line)
