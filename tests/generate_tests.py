import os

folder = os.path.dirname(os.path.abspath(__file__))


def make_file(name, stuff):
    with open(os.path.join(folder, name), "wb") as file:
        file.write(stuff)


make_file("empty.bin", b"")
make_file("repeated_A.bin", b"A" * 1000)
make_file("banana.bin", b"BANANA")
make_file("equal_ABCD.bin", b"ABCD")
make_file("binary_0_to_255.bin", bytes(range(256)))
make_file("banana_1000.bin", b"BANANA" * 1000)

print("All test files have been generated successfully!")
