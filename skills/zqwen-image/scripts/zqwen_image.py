#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.request
import urllib.error
from typing import Optional

API_URL = "https://sd.exacg.cc/api/v1/generate_image"
DEFAULT_MODEL_GENERATE = 4
DEFAULT_MODEL_EDIT = 19
DEFAULT_STEPS_Z = 8
DEFAULT_CFG = 7.0
DEFAULT_PORTRAIT = (1024, 1536)
DEFAULT_LANDSCAPE = (1536, 1024)
MAX_DIMENSION = 2048

LANDSCAPE_KEYWORDS = [
    "横版",
    "横向",
    "横构图",
    "宽幅",
    "横图",
    "横屏",
    "landscape",
    "wide",
    "widescreen",
]
PORTRAIT_KEYWORDS = [
    "竖版",
    "竖向",
    "纵向",
    "竖构图",
    "竖图",
    "竖屏",
    "portrait",
]

RATIO_KEYWORDS = {
    "1:1": (1536, 1536),
    "16:9": (2048, 1152),
    "9:16": (1152, 2048),
    "4:3": (1920, 1440),
    "3:4": (1440, 1920),
    "5:4": (2048, 1638),
    "4:5": (1638, 2048),
    "3:2": (2048, 1365),
    "2:3": (1365, 2048),
    "21:9": (2048, 878),
}



def get_workspace_root() -> str:
    return os.environ.get("OPENCLAW_WORKSPACE", "/home/node/.openclaw/workspace")


def get_state_path() -> str:
    return os.path.join(get_workspace_root(), ".openclaw", "zqwen_last.json")


def load_last_image() -> Optional[str]:
    path = get_state_path()
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("image_url")
    except Exception:
        return None


def save_last_image(payload: dict, response: dict) -> None:
    path = get_state_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = {
        "image_url": response.get("data", {}).get("image_url"),
        "image_id": response.get("data", {}).get("image_id"),
        "model_index": payload.get("model_index"),
        "prompt": payload.get("prompt"),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def require_key() -> str:
    key = os.getenv("EXACG_API_KEY")
    if not key:
        print("Missing EXACG_API_KEY in environment.", file=sys.stderr)
        sys.exit(2)
    return key


def call_api(payload: dict) -> dict:
    key = require_key()
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as res:
            text = res.read().decode("utf-8")
            data = json.loads(text) if text else {}
            status = res.status
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8")
        try:
            data = json.loads(text)
        except Exception:
            data = {"error": text}
        status = e.code
    except urllib.error.URLError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)

    if status != 200:
        print(json.dumps(data, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
    return data


def _infer_default_size(prompt: str) -> tuple[int, int]:
    text = (prompt or "").lower()
    for key, size in RATIO_KEYWORDS.items():
        if key in text:
            return size
    if any(k in text for k in LANDSCAPE_KEYWORDS):
        return DEFAULT_LANDSCAPE
    if any(k in text for k in PORTRAIT_KEYWORDS):
        return DEFAULT_PORTRAIT
    return DEFAULT_PORTRAIT


def _clamp_dimension(value: int) -> int:
    return min(value, MAX_DIMENSION)


def cmd_generate(args: argparse.Namespace) -> None:
    width = args.width
    height = args.height
    if width is None or height is None:
        width, height = _infer_default_size(args.prompt)
    width = _clamp_dimension(width)
    height = _clamp_dimension(height)
    payload = {
        "prompt": args.prompt,
        "negative_prompt": args.negative_prompt or "",
        "width": width,
        "height": height,
        "steps": args.steps,
        "cfg": args.cfg,
        "model_index": args.model_index,
        "seed": args.seed,
    }
    data = call_api(payload)
    if data.get("success"):
        save_last_image(payload, data)
    print(json.dumps(data, ensure_ascii=False))


def cmd_edit(args: argparse.Namespace) -> None:
    image_source = args.image_source
    if args.use_last:
        image_source = load_last_image()
    if not image_source:
        print("Missing image_source. Provide --image-source or use --use-last.", file=sys.stderr)
        sys.exit(2)
    payload = {
        "prompt": args.prompt,
        "model_index": args.model_index,
        "image_source": image_source,
    }
    data = call_api(payload)
    if data.get("success"):
        save_last_image(payload, data)
    print(json.dumps(data, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Z-Image generate + Qwen edit for exacg API")
    sub = p.add_subparsers(dest="command", required=True)

    g = sub.add_parser("generate", help="Generate image with Z-Image (default model_index=4)")
    g.add_argument("--prompt", required=True, help="Text prompt")
    g.add_argument("--negative-prompt", default="", help="Negative prompt")
    g.add_argument("--width", type=int, default=None)
    g.add_argument("--height", type=int, default=None)
    g.add_argument("--steps", type=int, default=DEFAULT_STEPS_Z)
    g.add_argument("--cfg", type=float, default=DEFAULT_CFG)
    g.add_argument("--model-index", type=int, default=DEFAULT_MODEL_GENERATE)
    g.add_argument("--seed", type=int, default=-1)
    g.set_defaults(func=cmd_generate)

    e = sub.add_parser("edit", help="Edit image with Qwen (default model_index=19)")
    e.add_argument("--prompt", required=True, help="Edit instruction")
    e.add_argument("--image-source", help="Public URL of source image")
    e.add_argument("--use-last", action="store_true", help="Use last image from state file")
    e.add_argument("--model-index", type=int, default=DEFAULT_MODEL_EDIT)
    e.set_defaults(func=cmd_edit)

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
