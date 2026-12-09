import os

# Entry for make.fun: One Instant Noodle Pack, One Genius Upgrade.
# Writes exactly one line — the entry — to /output/entry.txt.
# Peanut butter, lime, soft egg: packet noodles become a night-market stall.
LINE = "Stir a spoonful of peanut butter and a squeeze of lime into the broth, top with a soft egg — the packet noodles taste like a night-market stall now."
# 148 characters — inside the 180-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
