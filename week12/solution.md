# Week 12 — Solution: In-Order Traversal, by Hand

Posted after the deadline. Every trace below was checked against [`inorder_traversal.py`](./inorder_traversal.py). For each tree, both versions process the nodes in ascending order, as an in-order traversal of a binary search tree must.

**On counting parked calls.** Some of you counted the calls on empty subtrees (`in_order(None)`) and some did not. Both are fine if you are consistent. Below, the first number counts every call that is open at the same moment, **including** the one on `None`. The number in brackets leaves it out. Either way, B and C come out the same as each other, and that is the point of question 5.

## Tree A: insert 50, 40, 60, 45, 55

```text
        50
       /  \
     40    60
       \   /
       45 55
```

55 is larger than 50, so it goes right, to 60; it is smaller than 60, so it becomes 60's **left** child. It is not a child of 45.

### Recursive

```text
in_order(50)
    in_order(40)
        in_order(None)          nothing to do
        process 40
        in_order(45)
            in_order(None)      nothing to do
            process 45
            in_order(None)      nothing to do
    process 50
    in_order(60)
        in_order(55)
            in_order(None)      nothing to do
            process 55
            in_order(None)      nothing to do
        process 60
        in_order(None)          nothing to do
```

**Largest number of parked calls: 4** (3 without the `None` call): `in_order(50)` → `in_order(40)` → `in_order(45)` → `in_order(None)`, and again on the right through 60 and 55.

### Iterative

| Step | Action | `current` afterwards | Stack (bottom → top) | Processed so far |
|---|---|---|---|---|
| 1 | push 50, go left | 40 | 50 | |
| 2 | push 40, go left | None | 50, 40 | |
| 3 | pop 40, process, go right | 45 | 50 | 40 |
| 4 | push 45, go left | None | 50, 45 | 40 |
| 5 | pop 45, process, go right | None | 50 | 40, 45 |
| 6 | pop 50, process, go right | 60 | *(empty)* | 40, 45, 50 |
| 7 | push 60, go left | 55 | 60 | 40, 45, 50 |
| 8 | push 55, go left | None | 60, 55 | 40, 45, 50 |
| 9 | pop 55, process, go right | None | 60 | 40, 45, 50, 55 |
| 10 | pop 60, process, go right | None | *(empty)* | 40, 45, 50, 55, 60 |

**Largest the stack gets: 2.**

## Tree B: insert 40, 30, 20, 10

```text
            40
           /
         30
        /
      20
     /
   10
```

### Recursive

```text
in_order(40)
    in_order(30)
        in_order(20)
            in_order(10)
                in_order(None)  nothing to do
                process 10
                in_order(None)  nothing to do
            process 20
            in_order(None)      nothing to do
        process 30
        in_order(None)          nothing to do
    process 40
    in_order(None)              nothing to do
```

**Largest number of parked calls: 5** (4 without the `None` call): 40 → 30 → 20 → 10 → None.

### Iterative

| Step | Action | `current` afterwards | Stack (bottom → top) | Processed so far |
|---|---|---|---|---|
| 1 | push 40, go left | 30 | 40 | |
| 2 | push 30, go left | 20 | 40, 30 | |
| 3 | push 20, go left | 10 | 40, 30, 20 | |
| 4 | push 10, go left | None | 40, 30, 20, 10 | |
| 5 | pop 10, process, go right | None | 40, 30, 20 | 10 |
| 6 | pop 20, process, go right | None | 40, 30 | 10, 20 |
| 7 | pop 30, process, go right | None | 40 | 10, 20, 30 |
| 8 | pop 40, process, go right | None | *(empty)* | 10, 20, 30, 40 |

**Largest the stack gets: 4.**

## Tree C: insert 10, 20, 30, 40

```text
   10
     \
      20
        \
         30
           \
            40
```

### Recursive

```text
in_order(10)
    in_order(None)              nothing to do
    process 10
    in_order(20)
        in_order(None)          nothing to do
        process 20
        in_order(30)
            in_order(None)      nothing to do
            process 30
            in_order(40)
                in_order(None)  nothing to do
                process 40
                in_order(None)  nothing to do
```

**Largest number of parked calls: 5** (4 without the `None` call): 10 → 20 → 30 → 40 → None. Look at the indentation: each call on the right child starts *inside* its parent's call, so the parent stays parked until the very end. Processing 10 early does not finish `in_order(10)`. It still has to come back from `in_order(20)`.

### Iterative

| Step | Action | `current` afterwards | Stack (bottom → top) | Processed so far |
|---|---|---|---|---|
| 1 | push 10, go left | None | 10 | |
| 2 | pop 10, process, go right | 20 | *(empty)* | 10 |
| 3 | push 20, go left | None | 20 | 10 |
| 4 | pop 20, process, go right | 30 | *(empty)* | 10, 20 |
| 5 | push 30, go left | None | 30 | 10, 20 |
| 6 | pop 30, process, go right | 40 | *(empty)* | 10, 20, 30 |
| 7 | push 40, go left | None | 40 | 10, 20, 30 |
| 8 | pop 40, process, go right | None | *(empty)* | 10, 20, 30, 40 |

**Largest the stack gets: 1.**

## Summary

| Tree | Parked calls, recursive | Largest stack, iterative |
|---|---|---|
| A | 4 (3) | 2 |
| B | 5 (4) | 4 |
| C | 5 (4) | 1 |

## Question 5

The shape changes the answer for the **iterative** version (B needs 4, C needs 1), and not for the **recursive** one (5 for both).

- **Recursive:** a call stays parked until *both* of its subtrees are done, whether the child is on the left or on the right. So the number of parked calls follows the **height** of the tree, the longest path from the root down. B and C are both chains of four, so both reach the same depth.
- **Iterative:** we push a node only while going **left**, and we pop it before going right. So the stack holds the nodes along a run of left links, and the length of the longest such run sets its size. B is all left links, so everything is on the stack at once. C has no left links, so each node is popped before the next one is pushed.

## Question 6

Insert the numbers 1 to 1,000,000 in increasing order and you get Tree C, a million nodes long. The recursive version parks a million calls. Python stops at about a thousand (`RecursionError`), and Java runs out of call stack (`StackOverflowError`). The iterative version never holds more than one node. **That is the tree where the difference matters.**

It does not matter for a **balanced** tree: a million nodes is only about $\log_2 10^6 \approx 20$ levels high, so both versions hold about 20 things at a time. It also does not help much for a tree like **B** (inserted in decreasing order): the iterative stack grows to a million too. But that stack is an ordinary list on the heap, which can grow, so the iterative version still finishes where the recursive one crashes.

The general lesson is that both costs follow the tree's shape, and a binary search tree's shape follows the order of insertion. This is why balanced trees (AVL, red-black) exist.
