import os

ENTRY = "I can't go to the gym today — my muscles filed a restraining order after yesterday's stairs, and legally I have to respect the distance."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
