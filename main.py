import sys

from huffman import compressing
from decompressor import decompress_file


def main():
    stuff = sys.argv

    if len(stuff) != 4:
        print("Error: write it like this:", file=sys.stderr)
        print("python main.py compress in_file out_file", file=sys.stderr)
        print("python main.py decompress in_file out_file", file=sys.stderr)
        return 1

    what_to_do = stuff[1]
    in_file = stuff[2]
    out_file = stuff[3]

    try:
        if what_to_do == "compress":
            old_size, new_size, saved = compressing(in_file, out_file)

            print(f"Original size: {old_size} bytes")
            print(f"Archive size: {new_size} bytes")

            if saved is None:
                print("Percentage saved: N/A")
            else:
                print(f"Percentage saved: {saved:.2f}%")

        elif what_to_do == "decompress":
            how_many = decompress_file(in_file, out_file)
            print(f"Decompression successful: {how_many} bytes restored.")

        else:
            print("Error: use compress or decompress", file=sys.stderr)
            return 1

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
