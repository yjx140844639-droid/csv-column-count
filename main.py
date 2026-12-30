"""Count CSV fields per line, following the brief's scanner exactly."""
import os

def count_fields(line):
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == 34:  # double quote
            if in_quotes and i + 1 < n and line[i + 1] == 34:
                i += 2
                continue
            in_quotes = not in_quotes
        elif c == 44 and not in_quotes:  # comma
            fields += 1
        i += 1
    return fields

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        for line in lines:
            f.write(str(count_fields(line)).encode() + b"\n")

if __name__ == "__main__":
    main()
