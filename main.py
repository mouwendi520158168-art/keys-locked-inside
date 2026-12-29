import os

SENTENCE = "This isn't a lockout, it's an intervention: after the fridge, your shoe, and once inside the lock itself, we needed a night where you couldn't lose us."


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
