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
    if isinstance(data, str):
        data = data.encode("utf-8")

    counts = {}
    for i in data:
        counts[i] = counts.get(i, 0) + 1
    return counts


def heaping(arr, n, i):
    smallest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] < arr[smallest]:
        smallest = left
    if right < n and arr[right] < arr[smallest]:
        smallest = right
    if smallest != i:
        arr[smallest], arr[i] = arr[i], arr[smallest]
        heaping(arr, n, smallest)


def min_heap(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heaping(arr, n, i)
    return arr


def pop_min(arr):
    smallestOne = arr[0]
    last_item = arr.pop()
    if arr:
        arr[0] = last_item
        heaping(arr, len(arr), 0)
    return smallestOne


def push_parent_frequecy_sum(array, terms):
    array.append(terms)
    i = len(array) - 1
    while i > 0:
        parent = (i - 1) // 2
        if array[i] < array[parent]:
            array[i], array[parent] = array[parent], array[i]
            i = parent
        else:
            break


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

    min_heap(arr)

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

        push_parent_frequecy_sum(
            arr,
            (total_counts, min_ascii_value, Counter, the_Whole_tree)
        )
        Counter += 1

    return arr[0][3]

def converting_ascii_to_binary(root):
    binaries = {}

    if root is None:
        return bit

    def walking(Tree, binaries):
        if Tree.is_leaf():
            bit[Tree.key] = binaries
            return

        walking(Tree.left, binaries + "0")
        walking(Tree.right, binaries + "1")

    walking(root, "")
    return binaries

def grouping_binaries(binaries):
    grouped = bytearray()

    for i in range(0, len(binaries), 8):
        small_groups = binaries[i:i + 8]
        small_groups = small_groups.ljust(8, "0")
        grouped.append(int(small_groups, 2))

    return bytes(grouped)

def compressing(in_, out):
    try:
        with open(in_, "rb") as file:
            inside_texts = file.read()
    except OSError as error:
        raise OSError(f"Failed to open or read '{in_}': {error}")

    counts = counting(inside_texts)
    root = construct_tree(counts)
    results = converting_ascii_to_binary(root)

    # Create the HUF1 header.
    value_at_the_top = "HUF1\n"
    value_at_the_top += str(len(counts)) + "\n"

    for key in sorted(counts):
        value_at_the_top += f"{key} {counts[key]}\n"

    value_at_the_top = value_at_the_top.encode("ascii")

    # Empty and single-byte files have no payload.
    if len(counts) <= 1:
        metaData = b""
    else:
        binaries = "".join(results[byte] for byte in inside_texts)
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

