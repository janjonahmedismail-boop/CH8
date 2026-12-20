#Write a program that counts and prints the number of lines, words, and characters in each file named on the command line (sys.argv[1:]).
import sys

for path in sys.argv[1:]:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        lines = text.splitlines()
        words = text.split()
        chars = len(text)
        print(f"{path}: {len(lines)} lines, {len(words)} words, {chars} chars")
    except OSError as e:
        print(f"{path}: error ({e})")
