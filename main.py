import os

LINE = "The rest of the README was in my context window; then it compacted, and 'works on my machine' is what survived."

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass

print(LINE)
