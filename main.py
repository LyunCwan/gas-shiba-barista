"""Shiba Barista Latte Art Sprint entry.

Copies the shipped picture (entry.jpg, 1024x1024) to
/output/entry.png, where the gate accepts PNG or JPEG bytes.
The picture: a focused Shiba in apron and bow tie, tongue out,
pouring a visible milk stream into a heart in the crema.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    # Gate: whole JPEG/PNG, at most 1 MiB and 1024x1024.
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
