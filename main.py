"""One-line entry for make.fun: Cat Hotel Review — One Line, No Mercy.

A cat reviews its human the way a guest reviews a hotel stay: the bed, the
staff, the minibar — and docks a star for service that only arrives after a
scream. The program writes the line to /output/entry.txt."""

import os

LINE = "Two stars: the bed is warm and the staff is obedient, but the minibar is a bowl they refill only after I scream at it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
