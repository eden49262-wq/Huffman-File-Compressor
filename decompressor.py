from huffman import build_tree


def read_line(data, position):
    end = data.find(b"\n", position)

    if end == -1:
        raise ValueError("Incomplete archive header.")

    return data[position:end], end + 1
