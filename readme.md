# Byte-Level Tokenizer (Trigram Frequency Analyzer)

## Hello !
## Before getting mad at me, yes the readme is made with ai because
## quite frankly, i cant explain things even if my life depended on it.
## Note that only the readme.md is made with ai, the code itself is made by myself without ai

A fast, optimized byte‑level tokenizer that scans text datasets, cleans them, and counts **all 3‑byte sequences (trigrams)** to identify the most frequent byte patterns.  
Designed for experimentation with custom tokenization, dictionary‑based compression, or subword discovery – without the complexity of BPE.

---

## 🚀 Features

- **Efficient single‑pass counting** – O(n) time using a Python dictionary.
- **Fast cleaning** – in‑place byte‑level case folding and removal of unwanted tokens (`<unk>`, `@-@`, en‑dash).
- **Filters singletons** – only keeps trigrams that appear at least twice, reducing noise.
- **Top‑N extraction** – uses `heapq.nlargest` to quickly get the most frequent trigrams.
- **Performance‑aware** – runs on a ~10 MB dataset in under 5 seconds – even on low‑power hardware.

---

## 🖥️ Performance (example run)

**Tested on:** Intel(R) Celeron(R) N4500 @ 1.10GHz (2 cores, 2 threads) – a low‑power, entry‑level CPU.

| Step                | Time     |
|---------------------|----------|
| Dataset cleaning    | 1.30 s   |
| Trigram counting    | 4.04 s   |
| **Total**           | **5.34 s** |

- Input size: **10.8 MB** (10827302 bytes)
- Cleaned size: **10.5 MB** (10491657 bytes)
- Removed: 335645 bytes (mostly unwanted tokens)

Despite the modest hardware, the tool processes ~2 MB of text per second – thanks to the single‑pass dictionary approach and in‑place byte manipulation.

---

## 🔧 How it works

1. **Load** – reads the dataset (default: `./train.csv`) as raw bytes.
2. **Clean** – removes `<unk>`, `@-@`, and en‑dash (`\xe2\x80\x93`), then lowercases all ASCII letters.
3. **Count** – slides a window of length 3 over the cleaned bytes, increments a dictionary counter.
4. **Filter** – removes all trigrams with a count of 1.
5. **Report** – prints the top 20 most frequent trigrams.

---

## 📦 Usage

```bash
python tokenizer.py
```

The script expects a file named `train.csv` in the same directory (or modify the path in `load_dataset()`).  
You can also change the `limit` parameter to read only a portion of the file.

---

## 📊 Example Output

After running, you'll see something like this:

```
Succefully loaded the dataset.
Dataset: ... | Dataset Len: 10827302 bytes

Cleaned Dataset of 335645 Bytes. Dataset cleaning took: 1.30067 Seconds.
Dataset: ... | Dataset Len: 10491657 bytes

Word count took: 4.04016 Seconds
The 20 biggest word count are:
1. b' th' : 176823
2. b'the' : 157280
3. b'he ' : 142517
4. b' , ' : 99913
5. b'ed ' : 83892
6. b' . ' : 73388
7. b' in' : 66108
8. b'nd ' : 65713
9. b' an' : 63573
10. b'and' : 62040
11. b' of' : 60544
12. b'of ' : 57149
13. b'er ' : 53831
14. b'in ' : 53562
15. b'on ' : 53374
16. b'ng ' : 51250
17. b'ing' : 50340
18. b' to' : 47735
19. b'to ' : 42545
20. b'as ' : 42115
```

---

## 🧠 Why this approach?

This tool is a first step toward building a **custom byte‑level tokenizer** that replaces frequent byte sequences with single tokens (e.g., `\x00`, `\x01`, …).  
It gives you a clear picture of which patterns are most common, so you can decide which ones to compress.

Unlike BPE, this method:

- Works with **fixed‑length** n‑grams (here trigrams).
- Is **simpler** and faster for initial analysis.
- Can be easily extended to other lengths (2, 4, 5, …) by changing the `length` parameter.

---

## 📁 Project Structure

```
.
├── tokenizer.py          # Main script
├── train.csv             # Input dataset (not included)
├── README.md             # This file
└── LICENSE               # (optional)
```

---

## 🔮 Next Steps (conceptual)

After identifying the most frequent trigrams, you can:

- Build a **vocabulary** of the top N trigrams.
- Assign a **unique token ID** to each (e.g., 0, 1, 2, …).
- Write an **encoder** that scans the input and replaces those trigrams with tokens.
- Measure compression and possibly add **variable‑length** tokens.

---

## 📝 License

MIT – feel free to use and modify.

---

## 🙌 Contributions

Issues and pull requests are welcome – especially if you add support for variable‑length n‑grams or a full tokenizer/encoder.
