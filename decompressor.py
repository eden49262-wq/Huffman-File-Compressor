from huffman import construct_tree, counting


def get_line(stuff, place):
    end_here = place

    while end_here < len(stuff):
        if stuff[end_here] == 10:
            return stuff[place:end_here], end_here + 1
        end_here = end_here + 1

    raise ValueError("Incomplete archive header.")


def make_number(thing, what_is_it):
    if not thing.isdigit():
        raise ValueError(f"Invalid {what_is_it}.")

    num_text = thing.decode("ascii")

    if len(num_text) > 1 and num_text[0] == "0":
        raise ValueError(f"Leading zero in {what_is_it}.")

    return int(num_text)


def read_top_part(stuff):
    first_line, where_now = get_line(stuff, 0)

    if first_line != b"HUF1":
        raise ValueError("Invalided archive file id.")

    second_line, where_now = get_line(stuff, where_now)
    how_many = make_number(second_line, "unique byte count counts")

    if how_many > 256:
        raise ValueError("Too many unique byte values.")

    freq_table = {}
    last_one = -1

    for _ in range(how_many):
        one_line, where_now = get_line(stuff, where_now)
        two_parts = one_line.split(b" ")

        if len(two_parts) != 2:
            raise ValueError("Missing or invalid frequency table entry.")

        byte_num = make_number(two_parts[0], "byte value")
        times = make_number(two_parts[1], "frequency")

        if byte_num > 255 or times <= 0:
            raise ValueError("Invalid frequency table values.")

        if byte_num <= last_one:
            raise ValueError("Frequency table is not in ascending order.")

        freq_table[byte_num] = times
        last_one = byte_num

    return freq_table, stuff[where_now:]


def decompress_file(in_file, out_file):

    try:
        with open(in_file, "rb") as file:
            all_stuff = file.read()
    except OSError as error:
        raise OSError(f"Cannot read archive: {error}")

    freqs, the_rest = read_top_part(all_stuff)

    total = 0
    for key in freqs:
        total = total + freqs[key]

    if not freqs:
        if the_rest:
            raise ValueError("Unexpected payload in empty archive.")

        final_result = b""

    elif len(freqs) == 1:
        if the_rest:
            raise ValueError("Single-byte archive must not have a payload.")

        for only_byte in freqs:
            times = freqs[only_byte]
            final_result = bytes([only_byte]) * times

    else:
        top = construct_tree(freqs)

        all_bits = ""
        for byte in the_rest:
            all_bits = all_bits + format(byte, "08b")

        answer = bytearray()
        now = top
        bit_place = 0

        while len(answer) < total:
            if bit_place == len(all_bits):
                raise ValueError(
                    "Payload ends before all expected bytes are decoded."
                )

            bit = all_bits[bit_place]
            bit_place = bit_place + 1

            if bit == "0":
                now = now.left
            else:
                now = now.right

            if now.is_leaf():
                answer.append(now.key)
                now = top

        left_over = all_bits[bit_place:]

        if len(left_over) >= 8:
            raise ValueError("Unexpected extra payload bytes.")

        if "1" in left_over:
            raise ValueError("Invalid non-zero padding bits.")

        check_freqs = counting(answer)

        if check_freqs != freqs:
            raise ValueError("Decoded frequencies do not match header.")

        final_result = bytes(answer)

    try:
        with open(out_file, "wb") as file:
            file.write(final_result)
    except OSError as error:
        raise OSError(f"Cannot write restored file: {error}")

    return len(final_result)
