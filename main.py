import os

LINE = "47 devices, one antenna, zero respect \u2014 I chose the doorbell."


def main():
    line = " ".join(LINE.split())[:200]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
