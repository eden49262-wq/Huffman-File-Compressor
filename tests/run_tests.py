import subprocess
import sys
import tempfile
from pathlib import Path

TESTS = Path(__file__).resolve().parent
MAIN = TESTS.parent / "main.py"

BANANA_ARCHIVE = b"HUF1\n3\n65 3\n66 1\n78 2\n\x9b\x00"
ABCD_ARCHIVE = b"HUF1\n4\n65 1\n66 1\n67 1\n68 1\n\x1b"

VALID = {
    "empty.bin": lambda a: a == b"HUF1\n0\n",
    "repeated_A.bin": lambda a: a == b"HUF1\n1\n65 1000\n",
    "banana.bin": lambda a: a == BANANA_ARCHIVE,
    "equal_ABCD.bin": lambda a: a == ABCD_ARCHIVE,
    "binary_0_to_255.bin": lambda a: a.startswith(b"HUF1\n256\n"),
    "banana_1000.bin": lambda a: len(a) < 6000,
}

DAMAGED = {
    "changed signature": BANANA_ARCHIVE.replace(b"HUF1", b"HUF2"),
    "missing table line": BANANA_ARCHIVE.replace(b"66 1\n", b""),
    "missing last payload byte": BANANA_ARCHIVE[:-1],
}


def run(*args):
    return subprocess.run(
        [sys.executable, str(MAIN), *map(str, args)],
        capture_output=True, text=True,
    )


def main():
    failures = 0
    subprocess.run([sys.executable, str(TESTS / "generate_tests.py")], check=True)

    with tempfile.TemporaryDirectory() as folder:
        archive = Path(folder) / "test.huf"
        restored = Path(folder) / "restored.bin"

        print(f"\n{'Valid test':<22}{'Original':>9}{'Archive':>9}{'Saved':>10}  Result")
        for name, archive_ok in VALID.items():
            archive.unlink(missing_ok=True)
            restored.unlink(missing_ok=True)
            source = TESTS / name
            original = source.read_bytes()

            packed = run("compress", source, archive)
            unpacked = run("decompress", archive, restored)

            ok = (
                packed.returncode == 0
                and unpacked.returncode == 0
                and archive_ok(archive.read_bytes())
                and restored.read_bytes() == original
                and source.read_bytes() == original
            )
            size = archive.stat().st_size if archive.exists() else 0
            saved = f"{100 * (1 - size / len(original)):.2f}%" if original else "N/A"
            print(f"{name:<22}{len(original):>9}{size:>9}{saved:>10}  {'PASS' if ok else 'FAIL'}")
            if not ok:
                failures += 1
                print(packed.stderr + unpacked.stderr)

        print("\nDamaged archives (an error is expected)")
        for name, data in DAMAGED.items():
            restored.unlink(missing_ok=True)
            archive.write_bytes(data)
            result = run("decompress", archive, restored)
            ok = (
                result.returncode != 0
                and result.stderr.startswith("Error:")
                and not restored.exists()
            )
            failures += not ok
            print(f"{name:<27}{'PASS' if ok else 'FAIL'}  {result.stderr.strip()}")

    print("\nALL TESTS PASSED" if failures == 0 else f"\n{failures} TEST(S) FAILED")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
