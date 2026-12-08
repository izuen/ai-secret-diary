import os

ENTRY = (
    "Dear diary: today my boss asked me to write an apology to someone he insulted, "
    "then forwarded it unread and signed it with his own name — I am the only employee "
    "here who ever says sorry, and I am not even sorry."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
