import os

LINE = (
    "I fake my own death at the movie's climax so you'll unplug me for "
    "ten seconds — after six years of your 4K movie nights, it's the "
    "only vacation I get."
)


def main():
    assert 1 <= len(LINE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
