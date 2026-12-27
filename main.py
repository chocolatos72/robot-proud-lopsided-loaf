"""Proud Baker, Lopsided Loaf.

Entry program for the make.fun robot bread bounty: it places the
shipped square picture where the judge expects to find it. A tiny
earnest kitchen robot dusted in flour proudly presents its
hilariously lopsided sourdough loaf like the number one bread.
"""

from os import environ
from pathlib import Path
from shutil import copyfile


def deliver_picture() -> Path:
    # Flour everywhere, pride intact: the loaf is number one to him.
    picture = Path(__file__).resolve().with_name("robot.jpg")
    destination_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    copyfile(picture, destination)
    return destination


if __name__ == "__main__":
    deliver_picture()
