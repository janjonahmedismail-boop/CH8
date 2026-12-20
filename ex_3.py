#Prompt the user for an input filename and an output filename. Open the input file in 'r' mode and the output file in 'w' mode, read line-by-line (readline()), and write each line to the output file.
inp = input("Input file: ")
out = input("Output file: ")

with open(inp, "r") as f_in, open(out, "w") as f_out:
    line = f_in.readline()
    while line:
        f_out.write(line)
        line = f_in.readline()
