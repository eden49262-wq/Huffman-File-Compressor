from pathlib import Path

TEST_FOLDER = Path(__file__).parent

(TEST_FOLDER / "empty.bin").write_bytes(b"")

(TEST_FOLDER / "repeated_A.bin").write_bytes(b"A" * 1000)

(TEST_FOLDER / "banana.bin").write_bytes(b"BANANA")

(TEST_FOLDER / "equal_ABCD.bin").write_bytes(b"ABCD")

(TEST_FOLDER / "binary_0_to_255.bin").write_bytes(
    bytes(range(256))
)

(TEST_FOLDER / "banana_1000.bin").write_bytes(
    b"BANANA" * 1000
)

print("All test files have been generated successfully!")
