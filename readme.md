# ByteGramTokenizer

**A fast, byte‑level tokenizer built from scratch in pure Python.**  
*( This README was written by AI - but the code is all mine. This project is the first project in months that i did without ai giving me code😅)*

---

## What it does

Scans any text (as bytes), counts **all overlapping n‑grams** (lengths 2-6), and returns the most frequent ones. Use it to:

- Build a custom token vocabulary (without BPE complexity)
- Find the most common byte patterns in your data
- Experiment with lossless compression via token substitution

---

## Features

- **One‑pass counting** - efficient dictionary lookups
- **Cleaning** - remove `<unk>`, `@-@`, en‑dash, and lowercase ASCII in‑place
- **Configurable n‑gram lengths** (2‑6) - just change `min_length` / `max_length`
- **Top‑N selection** - `heapq.nlargest` for speed
- **Lossless encode/decode** - round‑trip guaranteed
- **Save/load vocabulary** with `pickle` - train once, reuse forever

---

## Quick Start

```bash
# Run on your dataset (train.csv in same folder)
python tokenizer.py

# Read only 2²² bytes (4 MB) - useful for testing
python tokenizer.py 22
```

In your own code:

```python
import tokenizer

data = open("my_data.txt", "rb").read()
vocab = tokenizer.train_vocabulary(data, vocab_size=1024)
tokenizer.save_vocabulary(vocab, "my_vocab.bin")

encoded = tokenizer.encode(data, vocab)
decoded = tokenizer.decode(encoded, vocab)
assert decoded == data   # Lossless!
```

---

## Performance Example

**Hardware:** Intel Celeron N4500 @ 1.10 GHz (entry‑level)  
**Dataset:** 10.8 MB raw text → 10.5 MB cleaned

| Step | Time |
|------|------|
| Cleaning | ~1 s |
| Counting (5 lengths) | ~22 s |
| **Total** | **~23 s** |

- Vocabulary: 1024 tokens  
- Compression (tokens vs bytes): ~2.57×  
- Actual storage ratio (2‑byte tokens): ~1.29×

*Pure Python - good for experimentation, not for huge production datasets.*

---

## How it works (simple version)

1. **Clean** - remove garbage, lowercase letters (in‑place bytearray)
2. **Count** - slide a window of lengths 2‑6, count every n‑gram in a dictionary
3. **Score** - rank each n‑gram by `count × log(length)` - longer & frequent wins
4. **Select** - keep the top N (default 1024) as your vocabulary
5. **Encode** - scan left to right, take the longest matching token; otherwise emit raw byte
6. **Decode** - replace token IDs with their byte sequences; raw bytes (0‑255) pass through

---

## Project Structure

```
.
├── tokenizer.py        # The main script
├── train.csv           # Your dataset (not included)
├── vocab.bin           # Generated vocabulary (pickle)
└── README.md           # This file (AI‑generated, but code is real)
```

---

## Why not just use BPE?

- BPE is iterative and slower to train
- This is **one‑pass** - faster for exploring patterns
- You control the n‑gram lengths directly
- Great for learning how tokenization works under the hood

---

## License

MIT - free to use, modify, and share.

---

## Contributions welcome!

If you make it faster, add multiprocessing, or fix a bug - send a pull request.

---

*Made with ❤️ and a LOT of caffeine. ( at least 3 cups of coffee )*
