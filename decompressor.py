from huffman import build_tree


def read_line(data, position):
    end = data.find(b"\n", position)

    if end == -1:
        raise ValueError("Incomplete archive header.")

    return data[position:end], end + 1
def parse_number(value, field_name):
    try:
        text = value.decode("ascii")
    except UnicodeDecodeError:
        raise ValueError(f"Invalid {field_name}.")

    if not text or not text.isdigit():
        raise ValueError(f"Invalid {field_name}.")

    if len(text) > 1 and text[0] == "0":
        raise ValueError(f"Leading zero in {field_name}.")

    return int(text)