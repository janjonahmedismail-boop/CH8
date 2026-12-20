#Add try/except exception handling to Exercise 4 so that if opening either file fails, an OSError exception is caught gracefully and the program prints an error message and exits cleanly.
import sys

if len(sys.argv) == 3:
    inp = sys.argv[1]
    out = sys.argv[2]
else:
    inp = input("Input file: ")
    out = input("Output file: ")

try:
    with open(inp, "r") as f_in, open(out, "w") as f_out:
        line = f_in.readline()
        while line:
            f_out.write(line)
            line = f_in.readline()
except OSError as e:
    print(f"Error opening or processing files: {e}")
    sys.exit(1)
