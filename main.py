import os

entry = "Restart required. Your 37 unsaved tabs, the half-written email, and your meeting in 4 minutes have been noted and ignored. Restarting in 10:00. The 'Remind me later' button is decorative."

# 单行、无换行符
assert "\n" not in entry and "\r" not in entry, "entry contains a line break"
assert len(entry.splitlines()) == 1, "entry is not a single line"

# 长度不超过 199 字符
assert len(entry) <= 199, f"entry is {len(entry)} chars, exceeds 199"

# 以 UTF-8 写入 /output/entry.txt（目录不存在则创建），不加尾随换行符
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(entry)

print(f"wrote {len(entry)} chars to /output/entry.txt")
