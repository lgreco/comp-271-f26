# Week 15: Final assignment

The final assignment has two parts: a technical part and a reflection in
which you propose your final course grade.

## Due dates

| What | Due |
|---|---|
| Part 1: technical | **Sunday 12/6, 11:59 PM** |
| Part 2: final grade reflection | **Saturday 12/12, 3:00 PM** |

The reflection is due at the official end time of this course's final
exam, if we were sitting for one. We are not: there is no in-class final
exam.

If you prefer, you may turn in the technical part **at the same time as
your reflection**, by 3:00 PM on Saturday 12/12.

There are **two Sakai assignments** for this final week: **Part 1** for
the technical work and **Part 2** for the reflection. Submit each part to
its own assignment, even if you turn them in at the same time.

## Part 1: Technical, a hash table as an array of nodes

This week we built up the hash table: an array whose positions hold
chains of nodes. Monday's hotels gave us the ideas (deterministic
placement, collisions, chaining, load). Wednesday gave us the mechanics:
placing a node without a linked list class, keeping the load under 75%,
and resizing and redistributing when it is not. Most of that is already
in the given `hash_table.py`. Part 1 adds the last piece: resizing and
rehashing.

**Use your preferred AI system to write the code.** Your job is the
prompt: write one that gets the AI to complete `hash_table.py` as
described below. A good prompt says exactly what to build, how each
step must work, and which rules the code must follow. Then run what the
AI gives you and check it against this page. If it is wrong, refine your
prompt and try again. You may also write the code by hand if you prefer.

### Starting point: `hash_node.py` (given)

[`hash_node.py`](hash_node.py) holds the `HashNode` class, the building
block of every chain. It is called `HashNode`, not `Node`, so it does not
clash with the `Node` classes from earlier weeks. A `HashNode` has:

- `__init__(value)`: stores `value`, with `next` set to `None`;
- `get_next()`: returns the next node in the chain, or `None` at the end;
- `set_next(next_node)`: points this node at `next_node`;
- `__str__`: returns the node's value as a string.

Run it (`python3 hash_node.py`) to see a two-node chain built by
insertion at the head. **Do not change it.** Give it to your AI along
with your prompt, and require that `hash_table.py` imports it
(`from hash_node import HashNode`) and moves between nodes only with
`get_next()` and `set_next()`.

### Also given: the start of `hash_table.py`

[`hash_table.py`](hash_table.py) starts the `HashTable` class. Its data
lives in a plain Python list, the *underlying array*, with every position
starting as `None`. The constructor sets up:

- **capacity**: the length of the underlying array, starting at
  `INITIAL_CAPACITY` (2);
- **occupancy**: how many positions hold at least one node (0);
- **size**: how many nodes the table holds, across all chains (0);
- **resize_threshold**: the load at which the table resizes. It defaults
  to the constant `LOADING_FACTOR` (0.75) and can be set when the table
  is created, e.g. `HashTable(resize_threshold=0.5)`;
- **current_load**: occupancy ÷ capacity.

It also has:

- **`add(value)`**, which adds a `HashNode` carrying a string. The
  position is the string's own hash code modulo the capacity,
  `hash(value) % self.capacity`. The node goes in at the head of that
  position's chain in two lines (`set_next`, then take the position).
  Occupancy goes up only when the position was empty; size always goes
  up; the load is recomputed.
- **`__str__`**, which prints each position's chain and the numbers
  above.

Run it (`python3 hash_table.py`). As it stands, the table never grows:
with capacity 2, the load climbs to 1.00, past the threshold, and every
new name lands in one of two ever-longer chains.

### What you change in `hash_table.py`

Keep everything that is given. Give this file to your AI too, and require
it to build on the file rather than start over.

**Modify `add` so that, after every insertion, it checks the load.** If
`current_load` has reached `resize_threshold` (or gone past it), the
table must **resize and rehash** its underlying array:

1. Create a temporary array **twice the length** of the underlying
   array, every position `None`.
2. Walk every position of the old array, and every node of its chain
   (`while current is not None`).
3. For each node, compute its new position:
   `hash(value) % len(temporary)`. The modulus is now the **temporary**
   array's length.
4. Place the node there by insertion at the head, exactly as `add` does.
   Save `current.get_next()` **before** you move the node: `set_next`
   will overwrite it.
5. The temporary array becomes the underlying array. Update `capacity`,
   and recompute `occupancy` and `current_load`: chains may split or
   merge, so the old occupancy no longer holds. `size` does not change.
6. **Check again.** One doubling is not always enough. Load counts
   occupied positions, not nodes, so a table can hold many more nodes
   than positions; spread over the bigger array, they can fill it past
   the threshold again. Keep resizing and rehashing **while**
   `current_load` is at or above `resize_threshold`.

Copying position *i* to position *i* is wrong: the modulus changed, so
nodes move. It is like moving the class to a bigger room: you get more
elbow room, but not necessarily your old seat.

You may put the resize and rehash in a method of its own, called from
`add`.

### Rules

- No Python `dict` or `set`, and no `LinkedList` class. Only nodes in a
  list, moved with `get_next()` and `set_next()`.
- **Single-return rule:** every function and method has exactly one
  `return`, with no early return for guard conditions.
- Every class and method has a docstring and helpful comments.
- Under `if __name__ == "__main__":`, show that it works:
  - add enough values (for example, the names of people you know) to
    force **at least two** resizes, printing the table before and after
    each one;
  - show that the load stays below the threshold after every resize.

Python's `hash` for strings changes from run to run, so your positions
will differ between runs. Capacity, occupancy, size and load should
follow the same rules every time.

### What to submit for Part 1

Upload to the **Part 1** assignment in Sakai:

- `hash_table.py`, the version you built with the help of AI (or by
  hand).
- `prompt.txt`, a plain text file with the prompt or prompts you gave
  the AI. If you refined your prompt over several tries, include each
  one, in order.

If you do not submit a `prompt.txt`, I will assume you wrote the code
yourself.

We will work on Part 1 together in class on Friday. Bring a fully
charged laptop.

## Part 2: Final reflection and grade proposal


As with the midterm reflection, your
grade in this course is not added up from scores on individual
assignments. You propose it, based on your own honest account of how you
engaged with the course, and I review it. This essay is that account for
the whole term.

Write your reflection as a single essay, not a checklist, of roughly
200–400 words. Cover each of the areas below with specific detail: not
just a number, but what that number says about how you engaged with the
course. Submit it to the **Part 2** assignment in Sakai by
**3:00 PM on Saturday 12/12**, the official end time of this course's
final exam.

### What to cover

**Attendance.** How many class meetings did you miss this term, and how
does that compare with the [course attendance policy](https://lgreco.github.io/cdp/COMP271/organization.html#attendance-policy-attendance-is-required)?
If you missed meetings, say why in as much or as little detail as you
are comfortable sharing, and how you made up what you missed.

Count your absences the way the policy does:

- Arriving 5 or more minutes late, or leaving 5 or more minutes early,
  counts as a missed class.
- Absences the university classifies as excused do not count. Letting me
  know ahead of time is appreciated, but it does not make an absence
  excused.

The policy allows about 10% of class meetings, roughly five sessions in
our Monday/Wednesday/Friday schedule. For your proposal, that means:

- **5 or fewer absences** are within the policy.
- **6–10 absences** (more than 10% of meetings) have a serious impact on
  your final grade and **cannot justify an A**.
- **11 or more absences** (more than a quarter of meetings) **result in
  an F**.

**Homework submission.** How many assignments did you submit, and how
many, if any, did you miss? Include Part 1 of this final assignment. If
you missed one, what happened, and did you try to catch up even without
credit for it?

**Adherence to feedback.** This is the heart of how ungrading works in
this course: progress is measured by whether the issues identified in
feedback on one assignment show up again in the next. Look back over all
the feedback you received this term. Did you make the same mistake,
technical or otherwise, more than once? Be specific about which issue,
and whether you changed how you worked in response.

**Time spent outside class.** Roughly how many hours per week, outside
of class meetings, did you spend on this course: reading, practicing,
working on assignments? Was that consistent from week to week, or did it
vary? If you are not sure, say so rather than guessing a number that
sounds better.

**Class participation and engagement.** This area carries particular
weight. Showing up is not the same as taking part. Describe, with
specific examples, how you:

- **asked questions**, in class or outside it, when something was not
  clear;
- **offered to answer questions**, especially when you were not sure you
  had the exact right answer;
- **showed active participation**: following along, contributing to
  discussions and live coding, and staying engaged rather than
  distracted by your phone, laptop or other activities.

If your participation was not what you hoped, say so honestly.

**Since the midterm.** Reread your midterm reflection. Where did you
start the term, where are you now, and how well did you meet the
expectations set at the beginning of the course? If your midterm
reflection included a plan to improve, did you follow it?

### Proposing your final grade

Based on your answers above, propose a final course grade of **A, B, C,
D or F**. Your proposal must respect the attendance policy: with 6–10
absences you cannot propose an A, and 11 or more absences mean an F,
whatever the rest of your reflection says.
Within those limits, weigh class participation and engagement heavily.

If your term was a mix, doing well in some areas and not in
others, say so plainly and propose the grade that best reflects the
overall picture, with your reasoning. As with every reflection in this
course, your proposal is a starting point for my own determination, not
a final grade.

**End your reflection with this exact statement, filling in the
blank:**

> For the reasons above, I propose that my final course grade is ___

## Reading

- [Python's built-in `hash` function](https://docs.python.org/3/builtins/functions.html#hash):
  what `hash(value)` returns, the hash code that `hash_table.py` turns
  into a position with `% len(underlying)`.
- [Where hash tables came from](https://en.wikipedia.org/wiki/Hash_table#History)
  (Wikipedia, "Hash table", History section): chaining, what we built
  this week, goes back to a 1953 IBM memo by Hans Peter Luhn. Linear
  probing, Monday's "plus one" hotel, is credited to Gene Amdahl. Arnold
  Dumey published the remainder (modulo) as a hash function. Later
  sections of the same article match the rest of the week:
  [load factor](https://en.wikipedia.org/wiki/Hash_table#Load_factor),
  [separate chaining](https://en.wikipedia.org/wiki/Hash_table#Separate_chaining),
  and [dynamic resizing](https://en.wikipedia.org/wiki/Hash_table#Dynamic_resizing).
