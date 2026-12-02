"""A hash table built as an array of chains of HashNodes.

The underlying array is a plain Python list. Each position holds either
None (empty) or the first HashNode of a chain. Four numbers describe the
table at any moment:

    capacity      how many positions the underlying array has
    occupancy     how many of those positions hold at least one node
    size          how many nodes (values) the table holds, across all chains
    current_load  occupancy / capacity

Example, capacity 4:

    +---+
    | 0 | -> None
    +---+
    | 1 | -> [ "Ali" ] -> [ "Leo" ] -> None
    +---+
    | 2 | -> None
    +---+
    | 3 | -> [ "Mia" ] -> None
    +---+

    capacity 4, occupancy 2 (positions 1 and 3), size 3 (three nodes),
    current_load 2 / 4 = 0.5

The rule we enforce: current_load must stay below the resize threshold
(75% unless chosen otherwise). We cannot control how long each chain
gets, because the hash formula decides where every value goes. We can
control the load, by resizing the underlying array when the threshold is
reached.
"""

from hash_node import HashNode


class HashTable:
    """A hash table of values, stored in chains of HashNodes."""

    # Keep at least 25% of positions free: "what if the Pope comes?"
    LOADING_FACTOR = 0.75

    # A tiny starting array, so resizing happens early and often.
    INITIAL_CAPACITY = 2

    def __init__(self, resize_threshold: float = LOADING_FACTOR):
        """Create an empty hash table with INITIAL_CAPACITY positions.

        Args:
            resize_threshold: the load at which the table will resize. It
                defaults to LOADING_FACTOR (0.75). It must be greater than
                0 and at most 1; any other value is replaced by
                LOADING_FACTOR.
        """
        # The underlying array: every position starts empty (None). Later,
        # each position will hold the first HashNode of a chain.
        self.underlying = [None] * HashTable.INITIAL_CAPACITY

        # How many positions the underlying array has.
        self.capacity = HashTable.INITIAL_CAPACITY

        # How many positions hold at least one node. None yet.
        self.occupancy = 0

        # How many nodes the table holds, across all chains. None yet.
        self.size = 0

        # Pessimistic default: assume the requested threshold is unusable,
        # and accept it only if it makes sense. Load is occupancy / capacity,
        # so it can never exceed 1: a threshold above 1 would never trigger
        # a resize, and a threshold of 0 or less would trigger one forever.
        self.resize_threshold = HashTable.LOADING_FACTOR
        if 0 < resize_threshold <= 1:
            self.resize_threshold = resize_threshold

        # occupancy / capacity: 0 / 2 = 0.0 for an empty table.
        self.current_load = self.occupancy / self.capacity

    def add(self, value: str):
        """Add a HashNode carrying value to the table.

        The position comes from the string's own hash code, reduced modulo
        the capacity so it fits the underlying array. The new node goes in
        at the head of that position's chain: no traversal and no linked
        list class, just two lines.

        Example, capacity 2, where "Ali" and "Leo" hash to position 1:

            before:  1: Leo -> None
            after:   1: Ali -> Leo -> None

        Args:
            value: the string to store.
        """
        # Position: Python's hash() turns the string into a (large, possibly
        # negative) integer; % capacity maps it to 0 .. capacity - 1.
        # In Python, % with a positive capacity never returns a negative.
        position = hash(value) % self.capacity

        new_node = HashNode(value)

        # Housekeeping, part 1: if the position is empty, this node starts
        # a new chain, so one more position is occupied. Joining an
        # existing chain leaves occupancy unchanged. Check BEFORE placing.
        if self.underlying[position] is None:
            self.occupancy += 1

        # Placement, insertion at the head (the two lines from class):
        # point the new node at whatever is there now (a chain, or None)...
        new_node.set_next(self.underlying[position])
        # ...then let the new node take the position.
        self.underlying[position] = new_node

        # Housekeeping, part 2: one more node, one way or another.
        self.size += 1
        self.current_load = self.occupancy / self.capacity

        # FINAL ASSIGNMENT: if current_load has reached resize_threshold,
        # resize and rehash the underlying array (see the README, Part 1).

    def __str__(self) -> str:
        """Return each position with its chain, then the table's numbers.

        Example, for an empty table:

            0: None
            1: None
            capacity 2, occupancy 0, size 0, load 0.00 (resize at 0.75)

        Returns:
            A multi-line description of the table.
        """
        lines = []
        for position in range(self.capacity):
            # Walk this position's chain, collecting each node's value.
            chain = []
            current = self.underlying[position]
            while current is not None:
                chain.append(str(current))
                current = current.get_next()
            chain.append("None")  # every chain ends at None
            lines.append(f"{position}: {' -> '.join(chain)}")
        lines.append(
            f"capacity {self.capacity}, occupancy {self.occupancy}, "
            f"size {self.size}, load {self.current_load:.2f} "
            f"(resize at {self.resize_threshold:.2f})"
        )
        return "\n".join(lines)


if __name__ == "__main__":
    print(HashTable())  # default threshold, 0.75
    print()
    print(HashTable(resize_threshold=0.5))  # a stricter table
    print()

    # Add a few names. Python's string hashes change from run to run, so
    # the positions (and the chains) will differ every time you run this.
    # No resizing yet: with capacity 2, the load soon reaches 1.0.
    table = HashTable()
    for name in ["Leo", "Ali", "Mia", "Jacob", "Priya"]:
        table.add(name)
        print(f"after adding {name}:")
        print(table)
        print()
