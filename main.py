import os

TEXT = (
    "Sorry, my alarm did go off; I just heard it in a dream "
    "where I was already in this meeting, nodding like I understood."
)


def main():
    assert 1 <= len(TEXT) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
