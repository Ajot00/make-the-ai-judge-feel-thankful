"""Write the make-the-ai-judge-feel-thankful entry (189 bytes) to /output/entry.txt without a trailing newline."""

import os

TEXT = """The kettle is on.
Your chair is pulled out.
The light is low, and the evening
has nothing left to ask of you.
Stay while the steam rises.
When it fades, so does the day.
This hour is yours."""
# Keep the fixed entry at 189 UTF-8 bytes with no trailing newline.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as entry:
        entry.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as entry:
        written = entry.read()
        decoded = written.decode("utf-8")
        if (written != TEXT.encode("utf-8") or len(decoded.splitlines()) != 7
                or os.stat(entry.name).st_mode & 0o777 != 0o644):
            raise RuntimeError("entry.txt does not match the output contract")


if __name__ == "__main__":
    main()
