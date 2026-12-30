
from pathlib import Path

# The generated test files will be saved
# inside the tests folder.

TEST_FOLDER = Path(__file__).parent

# 1. Empty file
(TEST_FOLDER / "empty.bin").write_bytes(b"")

# 2. One repeated byte
(TEST_FOLDER / "repeated_A.bin").write_bytes(b"A" * 1000)

# 3. BANANA
(TEST_FOLDER / "banana.bin").write_bytes(b"BANANA")

# 4. Equal frequencies
(TEST_FOLDER / "equal_ABCD.bin").write_bytes(b"ABCD")

# 5. Binary data from 0 to 255
(TEST_FOLDER / "binary_0_to_255.bin").write_bytes(
    bytes(range(256))
)

# 6. BANANA repeated 1000 times
(TEST_FOLDER / "banana_1000.bin").write_bytes(
    b"BANANA" * 1000
)

print("All test files have been generated successfully!")
