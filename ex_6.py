#Create two text files with one name per line. Read both files passed on the command line and print ONLY the names that appear in both files.
import sys

if len(sys.argv) != 3:
    print("Usage: python common_names.py <file1> <file2>")
    sys.exit(1)

file1, file2 = sys.argv[1], sys.argv[2]

try:
    with open(file1, "r", encoding="utf-8") as f1:
        names1 = {line.strip() for line in f1 if line.strip()}
    with open(file2, "r", encoding="utf-8") as f2:
        names2 = {line.strip() for line in f2 if line.strip()}
except OSError as e:
    print(f"Error reading files: {e}")
    sys.exit(1)

for name in sorted(names1 & names2):
    print(name)
