"""Letter to Your Future Self: One Crypto Lesson.

Writes the entry letter to /output/entry.txt (1-500 chars, UTF-8).
"""

import os

ENTRY = """Dear future me,
On 1 November 2021 I watched SQUID climb to $2,861, then fall to $0.0008 in minutes — while the sell button did not work. Five thousand dollars of rent money, gone while I stared. The lesson isn't 'be careful.' It's this: before you trust a coin, buy one dollar and sell it. If you can't sell, you never owned it — you only donated. Keep the rent money out of the casino — the landlord takes cash, not apologies — and test the exit before you believe the price.
Love, past you"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
