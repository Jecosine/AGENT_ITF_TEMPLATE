"""Image utilities."""

import base64


def decode_base64_image(data: str) -> bytes:
    if "," in data:
        _, encoded = data.split(",", 1)
    else:
        encoded = data
    return base64.b64decode(encoded)
