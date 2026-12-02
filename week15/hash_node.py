"""The building block of our hash table: a node that can hang in a chain.

A hash table is an array of chains. Each position of the underlying array
holds either None (an empty position) or the first HashNode of a chain.
Every node points to the next node in its chain, and the last node points
to None.

    underlying array
    +---+
    | 0 | -> None
    +---+
    | 1 | -> [ "Ali" ] -> [ "Leo" ] -> None     <- a chain of two nodes
    +---+
    | 2 | -> None
    +---+
    | 3 | -> [ "Mia" ] -> None                  <- a chain of one node
    +---+

We call it HashNode, not Node, to avoid a name clash with the Node
classes of earlier weeks (linked lists, binary search trees, Huffman
trees).
"""


class HashNode:
    """A node of a chain in a hash table: a value and a pointer to the next node.

    The hash table never needs a separate linked list class. It strings
    HashNodes together by their next pointers, and inserting at the head
    of a chain takes two lines:

        new_node.set_next(underlying[position])  # point at the current head
        underlying[position] = new_node           # become the new head
    """

    def __init__(self, value):
        """Create a node holding value, not yet linked to any other node.

        Args:
            value: the data stored in this node, for example a name.
        """
        self.value = value  # the data this node carries
        self.next = None  # a new node points nowhere until it joins a chain

    def get_next(self):
        """Return the node after this one in the chain.

        Returns:
            The next HashNode, or None if this node is the last in its chain.
        """
        return self.next

    def set_next(self, next_node):
        """Point this node at next_node.

        Used when inserting at the head of a chain: the new node points to
        whatever was at that position before (another HashNode, or None if
        the position was empty).

        Args:
            next_node: the HashNode that should follow this one, or None to
                make this node the end of its chain.
        """
        self.next = next_node

    def __str__(self) -> str:
        """Return the node's value, e.g. "Ali".

        Only this node's value is shown, not the rest of the chain, so
        printing a node stays short. To print a whole chain, walk it with
        get_next() and print each node.

        Returns:
            The value as a string.
        """
        # str() handles values that are not strings, such as numbers.
        return str(self.value)


if __name__ == "__main__":
    # Build a two-node chain by inserting at the head, as the hash table will.
    head = HashNode("Leo")  # first value at this position: the chain is just "Leo"
    newcomer = HashNode("Ali")  # a second value hashes to the same position
    newcomer.set_next(head)  # the newcomer points at the current head...
    head = newcomer  # ...and becomes the new head

    # Walk the chain: Ali -> Leo -> None
    current = head
    while current is not None:
        print(current, end=" -> ")
        current = current.get_next()
    print(None)
