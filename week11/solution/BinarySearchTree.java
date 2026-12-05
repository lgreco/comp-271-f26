/*
 * Week 11 -- solution, posted after the deadline.
 *
 * Part B design answer.
 *
 * How a repeat is recorded: every Node carries a private int field, count,
 * that starts at 1 when the node is created, because creating a node IS the
 * first insertion of its value. When insertRec reaches a node whose value
 * equals the new one (compareTo returns 0), it adds one to that node's count
 * and lets the new node go. No node is added, so size, which counts DISTINCT
 * values, does not change.
 *
 * What changed in Node: the private field count, set to 1 in the
 * constructor, plus its accessor getCount() and mutator setCount().
 *
 * What changed in insertRec: only the final else branch (compareTo == 0),
 * which used to do nothing. It now calls
 * currentNode.setCount(currentNode.getCount() + 1).
 *
 * Which Python line the same idea changes: in bst.py's insert_rec, the line
 * "# Neither smaller nor larger: a duplicate, so do nothing." becomes an
 * else branch, "else: current_node.count += 1", and Node.__init__ gains
 * "self.count = 1".
 */

/**
 * A binary search tree of strings, ordered according to
 * {@link String#compareTo(String)}.
 * Each node's left and right links represent smaller and larger subtrees,
 * respectively. Inserting a value that is already stored does not add a node:
 * the tree counts the repeat (Week 11, Part B).
 */
public class BinarySearchTree {

    /**
     * The root is the entry point to every node in the tree; null means empty.
     */
    private Node root;
    /**
     * Track stored nodes separately so size can be reported without
     * traversing the tree. This is the number of DISTINCT values.
     */
    private int size;

    /** Creates an empty tree. */
    public BinarySearchTree() {
        // An empty tree has no root and no nodes. null is Java's None.
        this.root = null;
        this.size = 0;
    }

    /**
     * Accessor for the size of the tree.
     *
     * @return the number of distinct values stored
     */
    public int getSize() {
        // The field is private, so callers use this accessor instead.
        return this.size;
    } // method getSize

    /**
     * Starts inserting a value by creating its node and recursing from the root.
     *
     * @param value string to insert into the tree
     */
    public void insert(String value) {
        Node newNode = new Node(value);
        // The returned subtree root becomes the tree root. That is what makes the
        // very first insert work (an empty tree returns the new node) and it
        // leaves the root unchanged on every insert after that.
        this.root = this.insertRec(this.root, newNode);
    } // method insert

    /**
     * Recursively finds an insertion point and returns the root of the resulting
     * subtree. Returning the subtree root lets each recursive caller reconnect
     * the updated child link. A duplicate is counted, not added.
     *
     * @param currentNode root of the subtree currently being examined, or
     *                    {@code null}
     * @param newNode     node to insert into the subtree
     * @return root of the subtree after the insertion step
     */
    private Node insertRec(Node currentNode, Node newNode) {
        if (currentNode == null) {
            // An empty link is the insertion point. The new node becomes this
            // subtree, and the number of distinct values goes up by one.
            this.size++;
            currentNode = newNode;
        } else if (newNode.compareTo(currentNode) < 0) {
            // Smaller: go left, and store the result back as the left child.
            currentNode.setLeft(this.insertRec(currentNode.getLeft(), newNode));
        } else if (newNode.compareTo(currentNode) > 0) {
            // Larger: go right, and store the result as the right child.
            currentNode.setRight(this.insertRec(currentNode.getRight(), newNode));
        } else {
            // PART B: neither smaller nor larger, so the value is already here.
            // The existing node remembers one more insertion; size does not
            // change, because size counts distinct values.
            currentNode.setCount(currentNode.getCount() + 1);
        }
        // One return, at the end: the new node in the base case, otherwise the
        // node we were given.
        return currentNode;
    } // method insertRec

    /**
     * PART A: reports whether a value is stored in the tree.
     *
     * @param value string to look for
     * @return true if the value is in the tree, false otherwise
     */
    public boolean search(String value) {
        boolean found = false; // pessimistic: assume the value is not there
        // Wrap the string in a Node, as insert does, so compareTo can be used,
        // and start the recursion at the root.
        found = this.searchRec(this.root, new Node(value));
        return found;
    } // method search

    /**
     * PART A: recursive helper for search. Two base cases: an empty subtree
     * (the value is absent) and a matching node (it is present). Otherwise the
     * search continues in the left or the right subtree, never both.
     *
     * @param currentNode root of the subtree being searched, or {@code null}
     * @param target      node holding the value being looked for
     * @return true if the target's value is in this subtree, false otherwise
     */
    private boolean searchRec(Node currentNode, Node target) {
        boolean found = false; // pessimistic: an empty subtree contains nothing
        if (currentNode != null) {
            int comparison = target.compareTo(currentNode);
            if (comparison == 0) {
                // Neither smaller nor larger: this is the node we want.
                found = true;
            } else if (comparison < 0) {
                // Smaller: it can only be in the left subtree.
                found = this.searchRec(currentNode.getLeft(), target);
            } else {
                // Larger: it can only be in the right subtree.
                found = this.searchRec(currentNode.getRight(), target);
            }
        }
        return found;
    } // method searchRec

    /**
     * OPTIONAL: the same search with a while loop instead of recursion (the
     * 11/4 version). The variable current walks down the tree; the loop stops
     * at an empty link or at a match.
     *
     * @param value string to look for
     * @return true if the value is in the tree, false otherwise
     */
    public boolean searchIterative(String value) {
        boolean found = false; // pessimistic: assume the value is not there
        Node target = new Node(value);
        Node current = this.root;
        while (current != null && !found) {
            int comparison = target.compareTo(current);
            if (comparison == 0) {
                found = true; // the loop condition ends the walk; no break needed
            } else if (comparison < 0) {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
        }
        return found;
    } // method searchIterative

    /**
     * PART B: reports how many times a value has been inserted. It descends
     * the tree exactly like searchIterative, but on a match it reads the
     * node's count instead of just reporting that the value is there.
     *
     * @param value string to look for
     * @return number of insertions of the value; 0 if it was never inserted
     */
    public int frequency(String value) {
        int occurrences = 0; // pessimistic: assume the value is not there
        Node target = new Node(value);
        Node current = this.root;
        boolean done = false;
        while (current != null && !done) {
            int comparison = target.compareTo(current);
            if (comparison == 0) {
                occurrences = current.getCount();
                done = true;
            } else if (comparison < 0) {
                current = current.getLeft();
            } else {
                current = current.getRight();
            }
        }
        return occurrences;
    } // method frequency
}
