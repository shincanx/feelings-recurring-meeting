import os

# One-liner under the 140-character gate: loneliness, solved like a calendar invite.
TEXT = "I told my AI assistant I was lonely, so it booked a recurring meeting called Feelings (30 min, no agenda)."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
