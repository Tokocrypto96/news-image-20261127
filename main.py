#!/usr/bin/env python3
"""THE WORLD TODAY - Friday 27 November 2026 (make.fun news-image-20261127).

Entrypoint: copies the front-page image shipped in this repository to
``<MAKEFUN_OUTPUT_DIR>/entry.png`` (default ``/output/entry.png``).

Pure standard library, no network, no randomness: the output bytes are
always identical to the bundled ``entry.png``. The image itself was drawn
by draw_news.py (Pillow, DejaVu fonts) from facts verified against Reuters,
AP, BBC, Euronews and CNN reporting of 25-27 November 2026:

  Lead   - Kuwait intercepts an Iranian drone attack; two Italian
           technicians killed, four people hurt, Gulf flights diverted.
  Briefs - U.S. clears a $622m F-16 support sale for Ukraine; FCC clears
           SpaceX to launch 1m Starmind satellites; Kim Jong Un tours
           nuclear sites and vows more tactical arms; a driver is held
           after the Cairo tanker fire kills 31; judges urge dropping
           Netanyahu's bribery charge; Sinner is out of Australian Open
           2027. Plus: Hong Kong marks a year since the Wang Fuk Court
           fire (168 dead); drone strikes kill six in Gaza City.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("error: bundled entry.png not found next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("error: copied file size mismatch", file=sys.stderr)
        return 1
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
