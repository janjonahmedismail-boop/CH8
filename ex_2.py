#Revise Exercise 1 so that if the optional first command-line argument is '-t', the program prints ONLY the combined total number of lines, words, and characters across all files.
import sys

args = sys.argv[1:]
total_only = False

if args and args[0] == "-t":
    total_only = True
    args = args[1:]

total_lines = 0
total_words = 0
total_chars = 0

for path in args:
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            text = f.read()
        lines = len(text.splitlines())
        words = len(text.split())
        chars = len(text)

        total_lines += lines
        total_words += words
        total_chars += chars

        if not total_only:
            print(f"{path}: {lines} lines, {words} words, {chars} chars")
    except OSError as e:
        if not total_only:
            print(f"{path}: error ({e})")

if total_only:
    print(f"Total: {total_lines} lines, {total_words} words, {total_chars} chars")
