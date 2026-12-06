"""Shrink a VRM/GLB for web delivery: downscale textures, drop the thumbnail.

Usage:  python tools/optimize_vrm.py input.vrm output.vrm [max_texture_px]

The VRM thumbnail is replaced by a 16x16 placeholder (its texture index must
stay valid because the VRM metadata references it). All other images are
downscaled to ``max_texture_px`` (default 1024) and re-encoded as PNG when
they carry real transparency, otherwise as high-quality JPEG (much smaller).
"""

import io
import json
import struct
import sys

from PIL import Image


def _align4(n: int) -> int:
    return (n + 3) & ~3


def optimize(src: str, dst: str, max_px: int = 1024) -> None:
    data = open(src, "rb").read()
    magic, version, _total = struct.unpack("<4sII", data[:12])
    assert magic == b"glTF" and version == 2, "not a GLB v2 file"

    off = 12
    json_len, json_type = struct.unpack("<I4s", data[off : off + 8])
    assert json_type == b"JSON"
    doc = json.loads(data[off + 8 : off + 8 + json_len])
    off += 8 + json_len
    bin_len, bin_type = struct.unpack("<I4s", data[off : off + 8])
    assert bin_type == b"BIN\x00"
    blob = data[off + 8 : off + 8 + bin_len]

    views = doc["bufferViews"]
    thumb_idx = (
        doc.get("extensions", {}).get("VRM", {}).get("meta", {}).get("texture")
    )
    thumb_image = None
    if thumb_idx is not None and thumb_idx >= 0:
        thumb_image = doc["textures"][thumb_idx]["source"]

    replacements: dict[int, bytes] = {}
    for index, image in enumerate(doc.get("images", [])):
        view_index = image["bufferView"]
        raw = blob[
            views[view_index].get("byteOffset", 0) : views[view_index].get(
                "byteOffset", 0
            )
            + views[view_index]["byteLength"]
        ]
        img = Image.open(io.BytesIO(raw))
        if index == thumb_image:
            img = img.resize((16, 16))
        elif max(img.size) > max_px:
            ratio = max_px / max(img.size)
            img = img.resize(
                (max(1, round(img.width * ratio)), max(1, round(img.height * ratio))),
                Image.LANCZOS,
            )
        out = io.BytesIO()
        has_alpha = img.mode in ("RGBA", "LA") and img.getchannel("A").getextrema()[0] < 255
        if has_alpha or max(img.size) <= 256 or img.mode in ("P", "L", "LA"):
            img.save(out, format="PNG", optimize=True)
            image["mimeType"] = "image/png"
        else:
            img.convert("RGB").save(out, format="JPEG", quality=90, optimize=True)
            image["mimeType"] = "image/jpeg"
        replacements[view_index] = out.getvalue()

    new_blob = bytearray()
    for view_index, view in enumerate(views):
        start = view.get("byteOffset", 0)
        chunk = replacements.get(view_index, blob[start : start + view["byteLength"]])
        new_blob.extend(b"\x00" * (_align4(len(new_blob)) - len(new_blob)))
        view["byteOffset"] = len(new_blob)
        view["byteLength"] = len(chunk)
        new_blob.extend(chunk)
    new_blob.extend(b"\x00" * (_align4(len(new_blob)) - len(new_blob)))
    doc["buffers"][0]["byteLength"] = len(new_blob)

    json_bytes = json.dumps(doc, separators=(",", ":")).encode("utf-8")
    json_bytes += b" " * (_align4(len(json_bytes)) - len(json_bytes))
    total = 12 + 8 + len(json_bytes) + 8 + len(new_blob)
    with open(dst, "wb") as fh:
        fh.write(struct.pack("<4sII", b"glTF", 2, total))
        fh.write(struct.pack("<I4s", len(json_bytes), b"JSON"))
        fh.write(json_bytes)
        fh.write(struct.pack("<I4s", len(new_blob), b"BIN\x00"))
        fh.write(bytes(new_blob))
    print(f"{src}: {len(data) / 1e6:.1f} MB -> {dst}: {total / 1e6:.1f} MB")


if __name__ == "__main__":
    optimize(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1024)
