"""Print a structurally valid but NON-EXISTENT GitHub token to test push protection.

Format: ``ghp_`` + 30 random base62 chars + 6-char base62 CRC32 checksum. It is random,
was never issued by GitHub and grants nothing. Use it only for AC-SEC-02b.
"""

import secrets
import string
import zlib

ALPHABET = string.digits + string.ascii_uppercase + string.ascii_lowercase


def base62(value: int) -> str:
    out = ""
    while value:
        value, rem = divmod(value, 62)
        out = ALPHABET[rem] + out
    return out.rjust(6, "0")


body = "".join(secrets.choice(ALPHABET) for _ in range(30))
print("ghp_" + body + base62(zlib.crc32(body.encode())))
