# Week 14 — Solution: From the Huffman Tree to Hashing

Posted after the deadline. Part 2's code is in [`solution/FrequencyCounter.java`](./solution/FrequencyCounter.java). It passes all 14 given tests. The traces below agree with what [`huffman_codes.py`](./huffman_codes.py) prints.

## Part 1: the notepad with `pop()`

Internal nodes are named by frequency and path; leaves by symbol and path.

| Step | Pulled | Notepad afterwards (first → last) | Codes recorded so far |
|---|---|---|---|
| 0 | | (11, "") | |
| 1 | (11, "") | (7, "0"), (4, "1") | |
| 2 | (4, "1") | (7, "0"), (2, "10"), (2, "11") | |
| 3 | (2, "11") | (7, "0"), (2, "10"), (r, "110"), (d, "111") | |
| 4 | (d, "111") | (7, "0"), (2, "10"), (r, "110") | d=111 |
| 5 | (r, "110") | (7, "0"), (2, "10") | + r=110 |
| 6 | (2, "10") | (7, "0"), (' ', "100"), (w, "101") | |
| 7 | (w, "101") | (7, "0"), (' ', "100") | + w=101 |
| 8 | (' ', "100") | (7, "0") | + ' '=100 |
| 9 | (7, "0") | (4, "00"), (l, "01") | |
| 10 | (l, "01") | (4, "00") | + l=01 |
| 11 | (4, "00") | (2, "000"), (o, "001") | |
| 12 | (o, "001") | (2, "000") | + o=001 |
| 13 | (2, "000") | (h, "0000"), (e, "0001") | |
| 14 | (e, "0001") | (h, "0000") | + e=0001 |
| 15 | (h, "0000") | *(empty)* | + h=0000 |

- 15 pulls: one per node (8 leaves and 7 internal nodes).
- **Largest notepad: 4**, after step 3.
- The dictionary prints in the order `d, r, w, ' ', l, o, e, h`, right side first. The right child is written on the notepad last, so `pop()` takes it first.

## Part 1, step 4: the notepad with `pop(0)`

| Step | Pulled | Notepad afterwards (first → last) |
|---|---|---|
| 1 | (11, "") | (7, "0"), (4, "1") |
| 2 | (7, "0") | (4, "1"), (4, "00"), (l, "01") |
| 3 | (4, "1") | (4, "00"), (l, "01"), (2, "10"), (2, "11") |
| 4 | (4, "00") | (l, "01"), (2, "10"), (2, "11"), (2, "000"), (o, "001") |
| 5 | (l, "01") | (2, "10"), (2, "11"), (2, "000"), (o, "001") |
| 6 | (2, "10") | (2, "11"), (2, "000"), (o, "001"), (' ', "100"), (w, "101") |
| 7 | (2, "11") | (2, "000"), (o, "001"), (' ', "100"), (w, "101"), (r, "110"), (d, "111") |
| 8 | (2, "000") | (o, "001"), (' ', "100"), (w, "101"), (r, "110"), (d, "111"), (h, "0000"), (e, "0001") |
| 9–15 | the seven leaves, in that order | down to empty |

- **The dictionary does not change.** Each item on the notepad carries its own path, so a leaf gets the same code whenever it is reached.
- **The order of its entries does change:** `l, o, ' ', w, r, d, h, e`. That is level by level, shortest codes first: a **breadth-first** traversal. `pop()` made the notepad a stack, and `pop(0)` makes it a queue.
- **Largest notepad: 7**, after step 8, against 4 with `pop()`.

**Does the removal order matter for anything?** Not for correctness. It matters for **memory**, the same question as Week 12. The queue holds a whole level of the tree at once; on a bushy tree that is about half the leaves. The stack holds roughly one path plus the siblings it passed, which is about the tree's depth. (It also matters for the order in which the codes are found, if anything depends on that order.)

## Part 2: counting in Java

```java
for (int i = 0; i < message.length(); i++) {
    char c = message.charAt(i);
    if (c < ASCII_SIZE) {
        counts[c]++;
    }
}
```

- `counts[c]` works because a `char` is a whole number: `counts['l']` is `counts[108]`.
- The `if` skips characters with no slot. Without it, `"café"` would throw `ArrayIndexOutOfBoundsException` at `'é'` (233).
- In `printFrequencies`, print `"'" + (char) i + "' " + counts[i]`. The quote string has to come first: `(char) i + counts[i]` on its own *adds* two numbers, so `'l'` with count 3 prints `111`. The given tests do not check the printing, so the only way to catch this is to **run** `java FrequencyCounter` and look at the output.
- `java FrequencyCounter "now is the winter of"` prints 11 lines: `' ' 4`, `'e' 2`, `'f' 1`, `'h' 1`, `'i' 2`, `'n' 2`, `'o' 2`, `'r' 1`, `'s' 1`, `'t' 2`, `'w' 2`.

## Part 3: from an array to hashing

These were graded for being yours, not for matching an answer. Here is where Monday's class took them.

1. **Why one step?** The character *is* the index. The address of slot 108 is *computed* (the start of the array + 108 × 4 bytes, the address arithmetic from 11/09), not searched for. A table where the key is its own index is called a **direct-address table**.
2. **Why not `counts["winter"]`?** An array index must be a whole number in a fixed range, and a word is not one. Giving every possible word its own slot would take an enormous array: about 309 million slots for six-letter lowercase words alone, almost all of them empty.
3. **A rule from words to 0–999.** Most of you added the character codes and took the remainder mod 1000: `now` 340, `is` 220, `the` 321, `winter` 665, `of` 213. Any rule that always gives the same number for the same word works. A rule that uses the **position** of each letter, not just the letters, spreads words out better.
4. **Collisions.** With sum-of-codes, anagrams always collide: `now`, `own` and `won` are all 340. No rule can avoid collisions for every English word, because there are far more words than 1,000 slots (the **pigeonhole principle**). If two words share a slot, their counts are silently added together. Your fixes were the standard ones:
   - store the word next to its count, so you can tell the two apart;
   - if the slot is taken, use the next free slot (**linear probing**);
   - keep a short list of (word, count) pairs in each slot (**chaining**).

   These are the ideas the Week 15 hash table is built on.
