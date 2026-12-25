"""Write the toaster's one-line excuse to /output/entry.txt.

v1 draft: crumb-tray grudge. The brief names the crumb tray as an
example, so half the field will use it; kept as a first pass to
revise toward a more specific owner habit.
"""
import os

LINE = (
    "You have not emptied my crumb tray since March, so I burned "
    "your toast with nine months of old breakfast."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
