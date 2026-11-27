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


if __name__ == "__main__":
    main()
