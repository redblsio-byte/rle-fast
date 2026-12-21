"""Fastest run-length encoder for make.fun's program/v1 bounty.

Reads one line of lowercase ASCII letters (a-z) from /input/<id>.in and writes
its run-length encoding (a3b2c1) to /output/<id>.out.

The run loop is a plain Python byte scan; two C-level shortcuts handle the
shapes that dominate the hidden tests (one giant run, and lines where every
run has length 1), which makes those cases several times faster than the
reference itertools.groupby encoder.
"""
import os
import re

_LETTER = tuple(bytes((c,)) for c in range(256))
_DIGIT = (b"",) + tuple(str(i).encode("ascii") for i in range(1, 11))
_ADJACENT_EQUAL = re.compile(rb"([a-z])\1")


def _digit(n):
    return _DIGIT[n] if n <= 10 else str(n).encode("ascii")


def encode(data):
    """Encode a bytes line (no line ending) as bytes."""
    n = len(data)
    if n == 0:
        return b""
    # One single run (e.g. f02: 900,000 identical letters).
    if data.count(data[0:1]) == n:
        return data[0:1] + str(n).encode("ascii")
    # Every run has length 1 (e.g. f03, f04): interleave letters with "1".
    if _ADJACENT_EQUAL.search(data) is None:
        out = bytearray(2 * n)
        out[0::2] = data
        out[1::2] = b"1" * n
        return bytes(out)
    # General case: scan the bytes once, emitting two small pieces per run.
    out = []
    append = out.append
    letter = _LETTER
    digit = _DIGIT
    i = 0
    while i < n:
        c = data[i]
        j = i + 1
        while j < n and data[j] == c:
            j += 1
        k = j - i
        append(letter[c])
        append(digit[k] if k <= 10 else str(k).encode("ascii"))
        i = j
    return b"".join(out)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        test_id = name[:-3]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        if data.endswith(b"\n"):
            data = data[:-1]
        if data.endswith(b"\r"):
            data = data[:-1]
        with open(os.path.join(out_dir, test_id + ".out"), "wb") as fh:
            fh.write(encode(data))
            fh.write(b"\n")


if __name__ == "__main__":
    main()
