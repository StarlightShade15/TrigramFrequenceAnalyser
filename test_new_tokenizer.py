"""
==== Optimized Byte-Level Tokenizer ====
"""

import os, time, heapq
from colorama import init, Fore
from string import ascii_lowercase, ascii_uppercase

init(True)
ascii_lowercase = ascii_lowercase.encode()
ascii_uppercase = ascii_uppercase.encode()

def print_succ(message: str) -> None:
    print(f"{Fore.LIGHTGREEN_EX}{message}")

def print_err(message: str) -> None:
    print(f"{Fore.LIGHTRED_EX}{message}")

def load_dataset(limit: int = 0, path: str = f"./train.csv") -> bytes:
    if os.path.exists(path) == False:
        print_err(f"File \"{path}\" does not exist. Please make sure its in the same directory.")
        exit(1)

    with open(path, "rb") as f:
        if limit != 0:
            return f.read(limit)
        return f.read()

def clean_and_prepare_dataset(dataset: bytes) -> bytes:
    dataset = dataset.replace(b"<unk>", b"").replace(b"@-@", b"").replace(b"\xe2\x80\x93", b"")
    dataset = bytearray(dataset)
    for i, byte in enumerate(dataset):
        if byte in ascii_uppercase:
            dataset[i] = ascii_lowercase[ascii_uppercase.index(byte)]

    return bytes(dataset)

def find_and_count(dataset: bytes, length: int = 3) -> set[bytes, int]:
    seen: set[bytes, int] = {}
    words: list[bytes] = []

    for k in range(len(dataset) - length + 1):
        word = dataset[k:k+length]

        seen[word] = seen.get(word, 0) + 1

    for word in list(seen.keys()):
        if seen[word] == 1:
            seen.pop(word)

    return seen

def main() -> None:
    dataset: bytes = load_dataset()
    print_succ("Succefully loaded the dataset.")
    old_dataset_length: int = len(dataset)
    print(f"Dataset: {dataset[:1024]}... | Dataset Len: {old_dataset_length} bytes\n\n")

    start_time = time.perf_counter()
    dataset = clean_and_prepare_dataset(dataset)
    end_time = time.perf_counter()
    dataset_length: int = len(dataset)
    print(f"Cleaned Dataset of {old_dataset_length - dataset_length} Bytes. Dataset cleaning took: {(end_time - start_time):.5f} Seconds.\n\nDataset: {dataset[:1024]}... | Dataset Len: {dataset_length} bytes")
    
    start_time = time.perf_counter()
    seen: set[bytes, int] = find_and_count(dataset)
    end_time = time.perf_counter()
    print(f"Word count took: {(end_time - start_time):.5f} Seconds")
    print("The 20 biggest word count are:")
    top_20 = heapq.nlargest(20, seen.items(), key=lambda x: x[1])
    for i, (word, count) in enumerate(top_20, 1):
        print(f"{i}. {word} : {count}")
    exit(0)

if __name__ == "__main__":
    main()