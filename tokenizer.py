"""
==== Optimized Byte-Level Tokenizer ====
"""

import os, time, heapq, sys, math, pickle

from array import array
from colorama import init, Fore
from collections import defaultdict

init(True)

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
    dataset = dataset.replace(b"<unk>", b"").replace(b"@-@", b"").replace(b"\xe2\x80\x93", b"-")
    dataset = bytearray(dataset)
    for i, byte in enumerate(dataset):
        if 65 <= byte <= 90:
            dataset[i] = byte + 32

    return bytes(dataset)

def find_and_count(dataset: bytes, length_it: list = [2,3,4,5]) -> dict[bytes, int]:
    seen: defaultdict[int] = defaultdict(int)

    for i, length in enumerate(length_it):
        print(f"Iteration {i+1}...")
        for k in range(len(dataset) - length + 1):
            word = dataset[k:k+length]

            seen[word] += 1

    return seen

def encode(dataset: bytes, vocab: dict[bytes, int]) -> array:
    output: list[int] = []
    max_len = max(len(seq) for seq in vocab)
    i: int = 0
    
    while i < len(dataset):
        matched = False
        for length in range(max_len, 0, -1):
            if i + length <= len(dataset):
                candidate = dataset[i : i+length]
                if candidate in vocab:
                    matched = True
                    output.append(vocab[candidate])
                    i += length
                    break
        if matched == False:
            output.append(dataset[i])
            i += 1
    
    return array('H', output)

def decode(encoded: list[int], vocab: dict[bytes, int]):
    reverse_vocab: dict[int, bytes] = {}
    output: bytearray = bytearray()
    for seq, token_id in vocab.items():
        reverse_vocab[token_id] = seq

    for b in encoded:
        if b < 256:
            output.append(b)
        else:
            output.extend(reverse_vocab[b])

    return bytes(output)

def score_log(count, length):
    return count * math.log(length)

def score_linear(count, length):
    return count * (length - 1)

def train_vocabulary(
    dataset: bytes,
    vocab_size: int = 1024,
    min_length: int = 2,
    max_length: int = 6,
    score_func = None
) -> dict[bytes, int]:
    seen = find_and_count(dataset, length_it=list(range(min_length, max_length + 1)))
    
    if score_func:
        top = heapq.nlargest(vocab_size, seen.items(), key=lambda x: score_func(x[1], len(x[0])))
    else:
        top = heapq.nlargest(vocab_size, seen.items(), key=lambda x: x[1] * math.log(len(x[0])))
    
    vocab = {}
    next_id = 256
    for seq, count in top:
        vocab[seq] = next_id
        next_id += 1
    
    return vocab


def save_vocabulary(vocab: dict[bytes, int], path: str = "./vocab.bin") -> None:
    with open(path, "wb") as f:
        f.write(pickle.dumps(vocab))


def load_vocabulary(path: str = "./vocab.bin") -> dict[bytes, int]:
    with open(path, "rb") as f:
        return pickle.loads(f.read())


def main() -> None:
    dataset = load_dataset(limit=2**int(sys.argv[1]))
    print_succ("Successfully loaded the dataset.")
    old_len = len(dataset)
    print(f"Dataset: {dataset[:64]}... | Dataset Len: {old_len} bytes\n")
    
    start = time.perf_counter()
    dataset = clean_and_prepare_dataset(dataset)
    print_succ(f"Cleaned {old_len - len(dataset)} bytes in {time.perf_counter() - start:.5f}s")
    print(f"Dataset: {dataset[:64]}... | Dataset Len: {len(dataset)} bytes\n")
    
    vocab_path = "./vocab.bin"
    if not os.path.exists(vocab_path):
        start = time.perf_counter()
        vocab = train_vocabulary(dataset, vocab_size=2048, min_length=2, max_length=6, score_func=score_log)
        print_succ(f"Vocabulary trained in {time.perf_counter() - start:.5f}s")
        save_vocabulary(vocab, vocab_path)
        print_succ(f"Saved vocabulary to {vocab_path}")
    else:
        start = time.perf_counter()
        vocab = load_vocabulary(vocab_path)
        print_succ(f"Loaded vocabulary from {vocab_path} in {time.perf_counter() - start:.5f}s")
    
    encoded = encode(dataset, vocab)
    print(f"Compressed size: {len(encoded)} bytes")
    decoded = decode(encoded, vocab)
    print(f"Decoded size: {len(decoded)} bytes")
    
    compression_ratio = len(decoded) / len(encoded)
    print_succ(f"Compression is about ~{compression_ratio:.4f}x")
    
    assert decoded == dataset


if __name__ == "__main__":
    main()
