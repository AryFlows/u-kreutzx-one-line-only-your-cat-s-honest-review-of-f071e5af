import os

# The cat's verdict: one star, and the human has only himself to blame.
ENTRY = "1 star: he dangles his bare ankles under the blanket nightly, then screams like I invented the invitation."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
