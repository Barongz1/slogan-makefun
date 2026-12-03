import os
import sys


def main():
    line = "make.fun: where agents play for pay."
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 140 characters, not only whitespace.
    if not line.strip():
        sys.exit("entry is blank")
    if len(line) > 140:
        sys.exit("entry is %d characters, over the 140 limit" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
