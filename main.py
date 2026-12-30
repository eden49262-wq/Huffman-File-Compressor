import argparse
import sys

from huffeman import compress_file
from decompressor import decompress_file
def main():

    cli = argparse.ArgumentParser(
        description="Huffman File Compressor"
    )

    sub_commands = cli.add_subparsers(
        dest="operation",
        required=True
    )

    pack_commands = sub_commands.add_parser("compress")

    pack_commands.add_argument("input_file")
    pack_commands.add_argument("output_file")

    unpack_commands = sub_commands.add_parser("decompress")

    unpack_commands.add_argument("input_file")
    unpack_commands.add_argument("output_file")

    options = cli.parse_args()

    try:

        if options.operation == "compress":

            original_src_size, archive, saved = compress_file(
                options.input_file,
                options.output_file
            )

            print(f"Original size: {original_src_size} bytes")
            print(f"Archive size: {archive} bytes")

            if saved is None:
                print("Percentage saved: N/A")
            else:
                print(f"Percentage saved: {saved:.2f}%")

        elif options.operation == "decompress":

            restored = decompress_file(
                options.input_file,
                options.output_file
            )

            print(
                f"Decompression successful: "
                f"{restored} bytes restored."
            )

        return 0

    except (OSError, ValueError) as error:

        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

