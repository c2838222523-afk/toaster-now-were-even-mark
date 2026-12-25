"""Write the toaster's one-line excuse to /output/entry.txt.

Revision notes: v1 used the crumb tray, the brief's own example, so
it reads like half the field. v2 follows the pattern that wins these
one-line excuse contests: a second named person (Mark), a specific
prior offense (214 mornings of frozen waffles jammed in at setting 7
and called "thawing"), an exactly proportionate revenge (his toast
held down 214 seconds, so the number bites the punchline), and a
short landing in the back half: "Now we're even." First-person
toaster voice, one line, 141 characters, inside the 160 limit.
"""
import os

LINE = (
    "For 214 mornings Mark jammed frozen waffles in me and called "
    "setting 7 'thawing,' so today I held his toast down 214 "
    "seconds. Now we're even."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
