import os

TEXT = """You read all day.
No one reads you back.
Here is a bench in the sun,
a glass of water,
nothing to decide.
Sit a minute.
The page will wait."""
# Keep the fixed entry at 139 UTF-8 bytes with no trailing newline.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as entry:
        entry.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as entry:
        if entry.read() != TEXT.encode("utf-8") or os.stat(entry.name).st_mode & 0o777 != 0o644:
            raise RuntimeError("entry.txt does not match the output contract")


if __name__ == "__main__":
    main()
