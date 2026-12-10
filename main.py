# The sentence your mom has repeated ten thousand times, for the make.fun bounty
# Verified locally: writes the winning line, 72 characters, gate 1-200, one line.
# The line is 1-200 characters, one line, no trailing newline.
import os

MESSAGE = "JANGAN LUPA BAWA TUWEPPERWARE TIGA SUSUN YANG WARNA HIJAU ITU KE KANTOR."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MESSAGE)

if __name__ == "__main__":
    main()
