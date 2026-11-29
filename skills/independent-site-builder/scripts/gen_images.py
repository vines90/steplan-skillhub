#!/usr/bin/env python3
"""Batch image generation template for independent-site-builder skill.

Copy to <project>/scripts/gen_images.py and:
  1. Replace BRAND_STYLE with the project's color hexes and lighting mood.
  2. Replace JOBS with the project's image manifest.
  3. Run:  python3 scripts/gen_images.py
     Or for a few names only: python3 scripts/gen_images.py hero-home.jpg ...

Idempotent: skips files that already exist (>1KB).

Requires:
  pip3 install --break-system-packages volcenginesdkark
  export ARK_API_KEY=<your key>
"""
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from volcenginesdkarkruntime import Ark

API_KEY = os.environ.get("ARK_API_KEY")
if not API_KEY:
    print("ERROR: set ARK_API_KEY env var", file=sys.stderr)
    sys.exit(1)
MODEL = "doubao-seedream-4-0-250828"

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "images"
OUT.mkdir(parents=True, exist_ok=True)

client = Ark(base_url="https://ark.cn-beijing.volces.com/api/v3", api_key=API_KEY)

# ── EDIT ME — single style constraint applied to every prompt ──────────────
BRAND_STYLE = (
    "editorial fine-art photography, magazine cover quality, soft natural daylight, "
    "<palette description with hex codes>, "
    "shallow depth of field, fine grain texture, no text overlays, no logos, no watermark"
)

# ── EDIT ME — full image manifest ──────────────────────────────────────────
JOBS = [
    {
        "name": "hero-home.jpg",
        "size": "2848x1600",  # 16:9
        "prompt": (
            "<subject and composition>; "
            f"{BRAND_STYLE}; cinematic 16:9, premium B2B brand hero, no people"
        ),
    },
    # add more jobs...
]


def generate_one(job: dict) -> tuple[str, bool, str]:
    name = job["name"]
    out = OUT / name
    if out.exists() and out.stat().st_size > 1024:
        return name, True, "skip-exists"
    try:
        resp = client.images.generate(
            model=MODEL,
            prompt=job["prompt"],
            size=job["size"],
            response_format="url",
            watermark=False,
        )
        url = resp.data[0].url
        urllib.request.urlretrieve(url, out)
        return name, True, f"ok ({out.stat().st_size // 1024} KB)"
    except Exception as e:  # noqa: BLE001
        return name, False, f"FAIL: {e}"


def main():
    targets = JOBS
    if len(sys.argv) > 1:
        wanted = set(sys.argv[1:])
        targets = [j for j in JOBS if j["name"] in wanted]
        if not targets:
            print("No matching jobs.", file=sys.stderr)
            sys.exit(2)

    print(f"Generating {len(targets)} image(s) → {OUT}")
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(generate_one, j) for j in targets]
        for fut in as_completed(futures):
            name, ok, msg = fut.result()
            mark = "✓" if ok else "✗"
            print(f"  {mark} {name}  {msg}")
    print(f"Done in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
