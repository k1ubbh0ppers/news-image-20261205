"""News image entry for make.fun: 5 December 2026.

Copies the front-page image shipped in this repository to the output
file. The image sums up the world news of Saturday, 5 December 2026:

  - F-16 DOWN OVER HORMUZ (pilot rescued by drone boat)
  - HOSTAGES SEIZED AT PAKISTAN MINE (30 taken at Reko Diq, 5 killed)
  - TUNNEL FIRE KILLS 26 IN CHINA (truck blaze in Fujian)
  - US SHEDS JOBS, STOCKS SLIDE (NVIDIA sinks 7.8% on AI fears)

Standard library only, no network, fully deterministic: every run
writes the same bytes.
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise RuntimeError("copy size mismatch: %s -> %s" % (src, dst))
    print("Wrote %d bytes to %s" % (os.path.getsize(dst), dst))


if __name__ == "__main__":
    main()
