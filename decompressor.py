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

