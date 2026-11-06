"""Cover-art generation with a fallback chain of free image backends.

Backends are tried in order until one returns an image:

1. **cloudflare** — Workers AI, `@cf/black-forest-labs/flux-1-schnell`. Needs
   `CLOUDFLARE_ACCOUNT_ID` + `CLOUDFLARE_AI_TOKEN` in `.env` (token from the "Workers AI"
   template). The free allowance is 10,000 neurons/day and one 1024px cover costs ~58, so
   it's effectively unlimited for covers. No watermark. Skipped silently if unconfigured.
   **Does not accept a seed** — `--seed` only applies to Pollinations.
2. **pollinations** — keyless public endpoint. It has started returning 402 (Payment
   Required) for anonymous use, and when it does work it stamps a watermark, which is
   cropped off automatically here.

Both run FLUX, so covers keep the same look whichever one answers. This module only
*fetches* an image; uploading it to a playlist is `tools.set_playlist_image`.

Library use:
    from cover_art import generate_cover
    path, backend = generate_cover("warm americana wheat field at sunset", seed=7)

CLI use:
    python cover_art.py generate-cover "prompt..." [--out f.jpg] [--seed N] [--backend auto]
"""

from __future__ import annotations

import argparse
import base64
import io
import os
import sys
import tempfile
import urllib.parse

import requests
from dotenv import load_dotenv

load_dotenv()

DEFAULT_SIZE = 1024  # square; Spotify covers are 1:1
TIMEOUT = 120  # both services can be slow on a cold request

CLOUDFLARE_MODEL = "@cf/black-forest-labs/flux-1-schnell"
CLOUDFLARE_URL = "https://api.cloudflare.com/client/v4/accounts/{account}/ai/run/" + CLOUDFLARE_MODEL
CLOUDFLARE_STEPS = 8  # schnell's maximum; more steps = more painterly detail, still cheap

POLLINATIONS_URL = "https://image.pollinations.ai/prompt/"
POLLINATIONS_CROP = 0.08  # fraction of the edge the watermark/caption strip occupies

BACKENDS = ("cloudflare", "pollinations")


class BackendUnavailable(Exception):
    """The backend isn't configured — skip it without counting as a failure."""


# --------------------------------------------------------------------------- backends


def _cloudflare(prompt: str, size: int, seed: int | None) -> bytes:
    account = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip()
    token = os.getenv("CLOUDFLARE_AI_TOKEN", "").strip()
    if not account or not token:
        raise BackendUnavailable("CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_AI_TOKEN not set")
    # Workers AI's schnell schema rejects `seed` (400 "unevaluated properties '/seed'"),
    # so Cloudflare covers aren't reproducible — keep the image file, it's the record.
    body: dict = {"prompt": prompt, "steps": CLOUDFLARE_STEPS}
    r = requests.post(
        CLOUDFLARE_URL.format(account=account),
        headers={"Authorization": f"Bearer {token}"},
        json=body,
        timeout=TIMEOUT,
    )
    if r.status_code >= 400:
        # Cloudflare puts the useful reason in the JSON errors list, not the status line.
        try:
            errs = r.json().get("errors") or []
            msg = "; ".join(e.get("message", "") for e in errs) or r.text[:200]
        except ValueError:
            msg = r.text[:200]
        raise RuntimeError(f"Cloudflare {r.status_code}: {msg}")
    image_b64 = (r.json().get("result") or {}).get("image")
    if not image_b64:
        raise RuntimeError("Cloudflare returned no image in result")
    return _square(base64.b64decode(image_b64), size, crop=0.0)


def _pollinations(prompt: str, size: int, seed: int | None) -> bytes:
    params = {"width": size, "height": size, "nologo": "true"}
    if seed is not None:
        params["seed"] = seed
    url = POLLINATIONS_URL + urllib.parse.quote(prompt) + "?" + urllib.parse.urlencode(params)
    r = requests.get(url, timeout=TIMEOUT)
    r.raise_for_status()
    ctype = r.headers.get("content-type", "")
    if not ctype.startswith("image/"):
        raise RuntimeError(f"Pollinations returned non-image content ({ctype!r})")
    return _square(r.content, size, crop=POLLINATIONS_CROP)


_BACKEND_FNS = {"cloudflare": _cloudflare, "pollinations": _pollinations}


# --------------------------------------------------------------------------- helpers


def _square(data: bytes, size: int, crop: float) -> bytes:
    """Return `data` as a `size`x`size` JPEG, optionally trimming the bottom strip.

    `crop` removes that fraction of the height from the bottom (where Pollinations puts
    its watermark and garbled caption), plus half as much from each side so the image
    stays square before it's scaled back up to `size`.
    """
    from PIL import Image  # local import: only needed when an image actually arrives

    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size
    if crop:
        c = int(h * crop)
        im = im.crop((c // 2, 0, w - c // 2, h - c))
    if im.size != (size, size):
        im = im.resize((size, size), Image.LANCZOS)
    out = io.BytesIO()
    im.save(out, format="JPEG", quality=92)
    return out.getvalue()


def generate_cover(
    prompt: str,
    out_path: str | None = None,
    size: int = DEFAULT_SIZE,
    seed: int | None = None,
    backend: str = "auto",
) -> tuple[str, str]:
    """Generate a square cover from `prompt`, save it as JPEG, return (path, backend used).

    `backend="auto"` walks BACKENDS in order, skipping unconfigured ones and falling
    through on errors; naming a backend runs only that one. Raises RuntimeError listing
    every backend's failure if none produced an image.
    """
    order = BACKENDS if backend == "auto" else (backend,)
    failures: list[str] = []
    for name in order:
        try:
            data = _BACKEND_FNS[name](prompt, size, seed)
        except BackendUnavailable as e:
            failures.append(f"{name}: skipped ({e})")
            continue
        except Exception as e:  # fall through to the next backend
            failures.append(f"{name}: {e}")
            continue
        if out_path is None:
            fd, out_path = tempfile.mkstemp(prefix="cover_", suffix=".jpg")
            os.close(fd)
        with open(out_path, "wb") as f:
            f.write(data)
        for note in failures:
            print(f"  (fell back past {note})", file=sys.stderr)
        return out_path, name
    raise RuntimeError("no backend produced an image — " + " | ".join(failures))


# --------------------------------------------------------------------------- CLI


def _cmd_generate_cover(args) -> int:
    try:
        path, used = generate_cover(
            args.prompt,
            out_path=args.out,
            size=args.size,
            seed=args.seed,
            backend=getattr(args, "backend", "auto"),
        )
    except Exception as e:  # clean message, not a traceback (matches lastfm CLI)
        print(f"cover generation failed: {e}", file=sys.stderr)
        return 1
    print(path)
    print(f"  generated cover ({args.size}x{args.size}) via {used} -> {path}", file=sys.stderr)
    return 0


def add_generate_cover_args(gc: argparse.ArgumentParser) -> None:
    """Shared argument set, so cli.py and this module's CLI can't drift."""
    gc.add_argument("prompt", help="Image description (no text/words render well).")
    gc.add_argument("--out", help="Output path (default: a temp .jpg).")
    gc.add_argument("--size", type=int, default=DEFAULT_SIZE, help="Square edge in px.")
    gc.add_argument("--seed", type=int, default=None, help="Seed for reproducibility.")
    gc.add_argument(
        "--backend",
        choices=("auto",) + BACKENDS,
        default="auto",
        help="auto = try cloudflare, then pollinations (default).",
    )
    gc.set_defaults(func=_cmd_generate_cover)


def main() -> int:
    p = argparse.ArgumentParser(description="Cover-art generation (Cloudflare → Pollinations).")
    sub = p.add_subparsers(dest="cmd", required=True)
    add_generate_cover_args(sub.add_parser("generate-cover", help="Generate a square cover image."))
    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
