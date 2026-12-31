import os
import subprocess
import sys

folder = os.path.dirname(os.path.abspath(__file__))
main_file = os.path.join(folder, "..", "main.py")
zip_file = os.path.join(folder, "test.huf")
back_file = os.path.join(folder, "restored.tmp")

banana_zip = b"HUF1\n3\n65 3\n66 1\n78 2\n\x9b\x00"
abcd_zip = b"HUF1\n4\n65 1\n66 1\n67 1\n68 1\n\x1b"


def read_file(name):
    with open(name, "rb") as file:
        return file.read()


def delete_old_files():
    for name in [zip_file, back_file]:
        if os.path.exists(name):
            os.remove(name)


def run_main(what_to_do, in_file, out_file):
    return subprocess.run(
        [sys.executable, main_file, what_to_do, in_file, out_file],
        capture_output=True,
        text=True
    )


def zip_is_right(name, zipped):
    if name == "empty.bin":
        return zipped == b"HUF1\n0\n"
    if name == "repeated_A.bin":
        return zipped == b"HUF1\n1\n65 1000\n"
    if name == "banana.bin":
        return zipped == banana_zip
    if name == "equal_ABCD.bin":
        return zipped == abcd_zip
    if name == "banana_1000.bin":
        return len(zipped) < 6000
    return True


def test_good_file(name):
    delete_old_files()
    in_file = os.path.join(folder, name)
    before = read_file(in_file)
    print(name)

    first = run_main("compress", in_file, zip_file)
    if first.returncode != 0:
        print(first.stderr)
        print("Result: FAIL")
        print()
        return False

    print(first.stdout.strip())

    second = run_main("decompress", zip_file, back_file)
    if second.returncode != 0:
        print(second.stderr)
        print("Result: FAIL")
        print()
        return False

    zipped = read_file(zip_file)
    after = read_file(back_file)

    if after == before and read_file(in_file) == before and zip_is_right(name, zipped):
        print("Result: PASS")
        print()
        return True

    print("Result: FAIL")
    print()
    return False


def test_bad_file(name, bad_stuff):
    delete_old_files()

    with open(zip_file, "wb") as file:
        file.write(bad_stuff)

    answer = run_main("decompress", zip_file, back_file)
    message = answer.stderr.strip()

    if answer.returncode != 0 and message.startswith("Error:") and not os.path.exists(back_file):
        print(name, "- PASS -", message)
        return True

    print(name, "- FAIL -", message)
    return False


subprocess.run([sys.executable, os.path.join(folder, "generate_tests.py")], check=True)
print()

good_files = [
    "empty.bin",
    "repeated_A.bin",
    "banana.bin",
    "equal_ABCD.bin",
    "binary_0_to_255.bin",
    "banana_1000.bin"
]

failed = 0

for name in good_files:
    if not test_good_file(name):
        failed = failed + 1

print("Damaged archives (an error is expected)")

if not test_bad_file("changed signature", b"HUF2" + banana_zip[4:]):
    failed = failed + 1

if not test_bad_file("missing table line", banana_zip.replace(b"66 1\n", b"")):
    failed = failed + 1

if not test_bad_file("missing last payload byte", banana_zip[:-1]):
    failed = failed + 1

delete_old_files()
print()

if failed == 0:
    print("ALL TESTS PASSED")
else:
    print(failed, "TEST(S) FAILED")
    sys.exit(1)
