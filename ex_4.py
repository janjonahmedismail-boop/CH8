#Rewrite Exercise 3 so the input and output filenames are taken from command-line arguments if 2 arguments are supplied—otherwise, fall back to prompting the user with input().
import sys

if len(sys.argv) == 3:
    inp = sys.argv[1]
    out = sys.argv[2]
else:
    inp = input("Input file: ")
    out = input("Output file: ")

with open(inp, "r") as f_in, open(out, "w") as f_out:
    line = f_in.readline()
    while line:
        f_out.write(line)
        line = f_in.readline()
