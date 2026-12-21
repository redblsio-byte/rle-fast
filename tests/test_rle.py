import itertools, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from main import encode


def slow_ref(s):
    # s is str
    return "".join(ch + str(len(list(g))) for ch, g in itertools.groupby(s))


def ref_of_bytes(b):
    return slow_ref(b.decode("ascii")).encode("ascii")


def test_examples():
    assert encode(b"aaabbc") == b"a3b2c1"
    assert encode(b"abcd") == b"a1b1c1d1"
    assert encode(b"zzzzzzzzzz") == b"z10"


def test_single_letter_and_single_run():
    assert encode(b"g") == b"g1"
    assert encode(b"f" * 900000) == b"f900000"


def test_no_adjacent_equal():
    assert encode(b"wj" * 5) == b"w1j1" * 5


def test_alternating_alphabet():
    s = bytes(97 + ((117 - 97 + i) % 26) for i in range(200000))
    assert encode(s) == b"".join(bytes((c,)) + b"1" for c in s)


def test_general_mixed():
    rnd = random.Random(11)
    for _ in range(20):
        s = bytes(rnd.randrange(97, 123) for _ in range(5000))
        assert encode(s) == ref_of_bytes(s)


def test_all_same_letter_random_lengths():
    for n in (1, 9, 10, 11, 99, 100, 1000, 99999, 900000):
        s = b"q" * n
        assert encode(s) == b"q" + str(n).encode()


def test_runs_crossing_digit_boundaries():
    for k in (9, 10, 11, 99, 100, 999, 1000, 9999, 10000, 99999, 100000):
        s = b"ab" + b"c" * k + b"a"
        assert encode(s) == ("a1b1c%d" % k + "a1").encode()


def test_letter_returns_after_another():
    assert encode(b"abba") == b"a1b2a1"


def test_main_io(tmp_path=None):
    import subprocess, tempfile, pathlib
    root = pathlib.Path(tempfile.mkdtemp(prefix="rle_"))
    (root / "in").mkdir(); (root / "out").mkdir()
    (root / "in" / "f02.in").write_bytes(b"f" * 900000 + b"\n")
    (root / "in" / "f03.in").write_bytes(b"wj" * 102500 + b"\n")
    env = dict(os.environ, MAKEFUN_INPUT_DIR=str(root / "in"), MAKEFUN_OUTPUT_DIR=str(root / "out"))
    subprocess.run([sys.executable, "main.py"], cwd=os.path.dirname(os.path.dirname(__file__)), env=env, check=True)
    assert (root / "out" / "f02.out").read_bytes().strip() == b"f900000"
    assert (root / "out" / "f03.out").read_bytes().strip() == b"w1j1" * 102500


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
    print("all tests passed")
