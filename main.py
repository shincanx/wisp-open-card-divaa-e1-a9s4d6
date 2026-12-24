"""Entry point for DIVAA's Wisp Open golf card.

The card image (card.png) is drawn ahead of time by draw_card.py with
Pillow, because the grading room offers only the standard library.
This program simply copies that finished card, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.png (falling back to /output/entry.png),
so what the judge sees is exactly the card that was signed here.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    src = os.path.join(HERE, "card.png")
    if os.path.abspath(src) != os.path.abspath(dest):
        shutil.copyfile(src, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
