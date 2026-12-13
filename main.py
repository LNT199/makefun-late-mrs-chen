import os

LINE = "Sorry I'm late — for the third morning this week, my elderly neighbour Mrs. Chen mistook me for her grandson, fed me a pork bun, and only let me go after I promised to call more often."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if not out.endswith(".txt"):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
