from huffman import build_tree


def read_line(data, position):
    line_end_here = data.find(b"\n", position)

    if line_end_here == -1:
        raise ValueError("Incomplete archive header.")

    return data[position:line_end_here], line_end_here + 1
def parse_number(value, field_name):
    try:
        decoded_text = value.decode("ascii")
    except UnicodeDecodeError:
        raise ValueError(f"Invalid {field_name}.")

    if not decoded_text or not decoded_text.isdigit():
        raise ValueError(f"Invalid {field_name}.")

    if len(decoded_text) > 1 and decoded_text[0] == "0":
        raise ValueError(f"Leading zero in {field_name}.")

    return int(decoded_text)
def read_archive(data):
    file_id, position_index = read_line(data, 0)

    if file_id != b"HUF1":
        raise ValueError("Invalided archive file id.")

    line_size, position_index = read_line(data, position_index)
    unique_count = parse_number(line_size, "unique byte count counts")

    if unique_count > 256:
        raise ValueError("Too many unique byte values.")

    frequency_count = {}
    pre_seen_byte = -1

    for _ in range(unique_count):
        line, position_index = read_line(data, position_index)
        parts = line.split(b" ")

        if len(parts) != 2:
            raise ValueError("Missing or invalid frequency table entry.")

        code = parse_number(parts[0], "byte value")
        frequency = parse_number(parts[1], "frequency")

        if code > 255 or frequency <= 0:
            raise ValueError("Invalid frequency table values.")

        if code <= pre_seen_byte:
            raise ValueError("Frequency table is not in ascending order.")

        frequency_count[code] = frequency
        pre_seen_byte = code

    return frequency_count, data[position_index:]
def decompress_file(input_file, output_file):

    try:
        with open(input_file, "rb") as file:
            raw_archive = file.read()
    except OSError as error:
        raise OSError(f"Cannot read archive: {error}")

    frequencies, payload = read_archive(raw_archive)

    expected_size = sum(frequencies.values())
 
    if not frequencies:
        if payload:
            raise ValueError("Unexpected payload in empty archive.")

        restored = b""

    elif len(frequencies) == 1:
        if payload:
            raise ValueError("Single-byte archive must not have a payload.")

        byte_value = next(iter(frequencies))
        frequency = frequencies[byte_value]

        restored = bytes([byte_value]) * frequency

    else:
        root = build_tree(frequencies)

        lengths = {}

        def find_lengths(node, depth):
            if node.is_leaf():
                lengths[node.byte_value] = depth
                return

            if node.left is None or node.right is None:
                raise ValueError("Invalid Huffman tree.")

            find_lengths(node.left, depth + 1)
            find_lengths(node.right, depth + 1)

        find_lengths(root, 0)

        useful_bits = sum(
            frequencies[value] * lengths[value]
            for value in frequencies
        )

        expected_payload_size = (useful_bits + 7) // 8

        if len(payload) < expected_payload_size:
            raise ValueError(
                "Payload ends before all expected bytes are decoded."
            )

        if len(payload) > expected_payload_size:
            raise ValueError("Unexpected extra payload bytes.")

        if useful_bits % 8:
            padding = 8 - (useful_bits % 8)
            mask = (1 << padding) - 1

            if payload[-1] & mask:
                raise ValueError("Invalid non-zero padding bits.")

        output = bytearray()
        current = root

        for i in range(useful_bits):
            byte = payload[i // 8]

            bit = (byte >> (7 - (i % 8))) & 1

            if bit == 0:
                current = current.left
            else:
                current = current.right

            if current is None:
                raise ValueError("Invalid encoded bit sequence.")

            if current.is_leaf():
                output.append(current.byte_value)
                current = root

                if len(output) > expected_size:
                    raise ValueError("Decoded too many bytes.")

        if len(output) != expected_size:
            raise ValueError("Payload ended before decoding was complete.")

        if current is not root:
            raise ValueError("Payload ended in the middle of a code.")

        actual_frequencies = {}

        for byte in output:
            actual_frequencies[byte] = (
                actual_frequencies.get(byte, 0) + 1
            )

        if actual_frequencies != frequencies:
            raise ValueError("Decoded frequencies do not match header.")

        restored = bytes(output)

    try:
        with open(output_file, "wb") as file:
            file.write(restored)
    except OSError as error:
        raise OSError(f"Cannot write restored file: {error}")

    return len(restored)


