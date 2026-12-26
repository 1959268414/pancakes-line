#!/usr/bin/env python3
"""A one-line pancake recipe."""
import os
# Equal cups of flour and buttermilk, rest 10 minutes.
# Full cookable pancake recipe on a single line.
line = "One cup flour, one cup buttermilk, one egg, half teaspoon soda, rest 10 minutes; medium pan, flip when bubbles pop, butter the pan."
# Where the recipe line gets written to disk.
out_dir = "/output"
# The recipe creates the place it writes to.
os.makedirs(out_dir, exist_ok=True)
# The recipe goes in the entry.txt file.
path = os.path.join(out_dir, "entry.txt")
# The recipe is written here in UTF-8.
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
