import os

LINE = "The deadline and I had a race; it finished first because it wasn't also assigned three other deadlines."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: The Funniest Deadline Excuse (final)
