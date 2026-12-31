class Tree:
    def __init__(self, frequency, min_ascii_value, key=None, left=None, right=None):
        self.frequency = frequency
        self.min_ascii_value = min_ascii_value
        self.key = key
        self.left = left
        self.right = right

    def is_leaf(self):
        return self.key is not None


def counting(data):
    counts = {}
    for i in data:
        if i in counts:
            counts[i] +=1
        else:
            counts[i]=1
    return counts


def pop_min(arr):
    # look at every item and remember the smallest one
    smallest = 0
    for i in range(1, len(arr)):
        if arr[i] < arr[smallest]:
            smallest = i

    smallestOne = arr[smallest]
    del arr[smallest]
    return smallestOne


def construct_tree(counts):
    if not counts:
        return None
    arr = []
    Counter = 0

    for key in sorted(counts):
        count = counts[key]
        tree = Tree(count, key, key=key)
        arr.append((count, key, Counter, tree))
        Counter += 1

    while len(arr) > 1:
        first_pairs = pop_min(arr)
        second_pairs = pop_min(arr)

        first_tree = first_pairs[3]
        second_tree = second_pairs[3]

        total_counts = first_tree.frequency + second_tree.frequency
        min_ascii_value = min(first_tree.min_ascii_value, second_tree.min_ascii_value)

        the_Whole_tree = Tree(
            total_counts,
            min_ascii_value,
            left=first_tree,
            right=second_tree
        )

        arr.append((total_counts, min_ascii_value, Counter, the_Whole_tree))
        Counter += 1

    return arr[0][3]

def converting_ascii_to_binary(root):
    binaries = {}

    if root is None:
        return binaries

    def walking(node, path):
        if node.is_leaf():
            binaries[node.key] = path
            return

        walking(node.left, path + "0")
        walking(node.right, path + "1")

    walking(root, "")
    return binaries

def grouping_binaries(binaries):
    grouped = bytearray()

    for i in range(0, len(binaries), 8):
        small_groups = binaries[i:i + 8]
        while len(small_groups) < 8:
            small_groups = small_groups + "0"
        grouped.append(int(small_groups, 2))

    return bytes(grouped)

def compressing(in_, out):
    try:
        with open(in_, "rb") as file:
            inside_texts = file.read()
    except OSError as error:
        raise OSError(f"Cannot read input: {error}")

    counts = counting(inside_texts)
    root = construct_tree(counts)
    results = converting_ascii_to_binary(root)

    value_at_the_top = "HUF1\n"
    value_at_the_top += str(len(counts)) + "\n"

    for key in sorted(counts):
        value_at_the_top += f"{key} {counts[key]}\n"

    value_at_the_top = value_at_the_top.encode("ascii")
    if len(counts) <= 1:
        metaData = b""
    else:
        binaries = ""
        for byte in inside_texts:
            binaries = binaries + results[byte]
        metaData = grouping_binaries(binaries)

    converted_data = value_at_the_top + metaData

    try:
        with open(out, "wb") as file:
            file.write(converted_data)
    except OSError as error:
        raise OSError(f"Failed to create or write '{out}': {error}")

    original = len(inside_texts)
    converted = len(converted_data)

    if original == 0:
        stored = None
    else:
        stored = 100 * (1 - converted / original)

    return original, converted, stored
