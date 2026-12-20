#Read multiple name files passed on the command line (e.g., names_a.txt to names_d.txt) and print how many total times each name occurs across all files.
from collections import Counter
import sys

if len(sys.argv) < 2:
    print("Usage: python count_names.py <file1> <file2> ...")
    sys.exit(1)

counts = Counter()

for path in sys.argv[1:]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                name = line.strip()
                if name:
                    counts[name] += 1
    except OSError as e:
        print(f"{path}: error ({e})")

for name, count in sorted(counts.items()):
    print(f"{name}: {count}")
