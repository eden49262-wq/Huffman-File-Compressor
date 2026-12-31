# Huffman File Compressor

## 1. What is this project

This project make one file small using Huffman algorithm and binary tree.
It make a `.huf` file. After that it can return back the original file, and every byte is same like before.

## 2. We used

- Python 3
- Visual Studio Code
- Git
- GitHub

No need to install other library. No need to build.

## 3. The files

- `main.py` - this one is the main program, you run this one.
- `huffman.py` - this one make the tree and do the compress.
- `decompressor.py` - this one read the `.huf` file and return the original file.
- `tests/generate_tests.py` - this one make the test files.
- `tests/run_tests.py` - this one run all the tests.
- `report.pdf` - our project report.

## 4. How to run

First download the project and go inside the folder:

```
git clone https://github.com/eden49262-wq/Huffman-File-Compressor.git
cd Huffman-File-Compressor
```

To compress a file (put your file name in place of `notes.txt`):

```
python main.py compress notes.txt notes.huf
```

It will show the original size, the archive size and how much percent is saved.
If the file is very small the percent can be negative. This is normal, because the header also take space.

To return back the file:

```
python main.py decompress notes.huf restored.txt
```

If the `.huf` file is damaged, it show error and it not make the restored file.

## 5. How to test

Run this one:

```
python tests/run_tests.py
```

It make the test files, compress them, decompress them and check every byte is same.

We test with:

- empty file
- 1000 times A
- BANANA
- ABCD (all have same frequency)
- all bytes from 0 to 255
- BANANA 1000 times
- 3 damaged files (this must give error)

If everything is good, it say `ALL TESTS PASSED` at the end.

## 6. Who did it

- Ekram Ahmed: Huffman compression.
- Eden Abebaw: Huffman decompression.
- Both of us: joining the code and writing the documentation.
