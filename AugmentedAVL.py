# =====================================================================
# COL1101 -- Problem 1: Order Statistics in an AVL Tree
#
# Implement the methods of AugmentedAVL.
# Do not modify the Node class. Do not change any method name or
# parameter. Do not add code outside the AugmentedAVL class.
#
# Height: an empty subtree has height 0, a leaf has height 1.
# Size:   an empty subtree has size 0, a leaf has size 1.
# =====================================================================

# =====================================================================
# 1. Node class
# =====================================================================
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1
        self.subtree_size = 1
# # =====================================================================
# # 2. AugmentedBST class
# # =====================================================================
class AugmentedAVL:
    def __init__(self):
        self.root = None

    def _h(self, a):
        return a.height if a is not None else 0

    def _sz(self, a):
        return a.subtree_size if a is not None else 0

    def _update(self, a):
        if a is not None:
            lh = self._h(a.left)
            rh = self._h(a.right)
            a.height = 1 + (lh if lh > rh else rh)
            a.subtree_size = 1 + self._sz(a.left) + self._sz(a.right)

    def _rotate_left(self, y):
        x = y.right
        y.right = x.left
        if x.left is not None:
            x.left.parent = y
        x.parent = y.parent
        if y.parent is None:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        x.left = y
        y.parent = x
        self._update(y)
        self._update(x)
        return x

    def _rotate_right(self, y):
        x = y.left
        y.left = x.right
        if x.right is not None:
            x.right.parent = y
        x.parent = y.parent
        if y.parent is None:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x
        x.right = y
        y.parent = x
        self._update(y)
        self._update(x)
        return x

    def _rebalance(self, a):
        self._update(a)
        bf = self._h(a.left) - self._h(a.right)
        if bf > 1:
            if self._h(a.left.left) >= self._h(a.left.right):
                return self._rotate_right(a)
            else:
                a.left = self._rotate_left(a.left)
                return self._rotate_right(a)
        elif bf < -1:
            if self._h(a.right.right) >= self._h(a.right.left):
                return self._rotate_left(a)
            else:
                a.right = self._rotate_right(a.right)
                return self._rotate_left(a)
        return a

    def _find(self, x):
        curr = self.root
        while curr is not None and curr.key != x:
            if curr.key > x:
                curr = curr.left
            else:
                curr = curr.right
        return curr

    def _first(self, a):
        if a.left is None:
            return a
        return self._first(a.left)

    def insert(self, x):
        """Insert key x. If x is already present, do nothing. Returns nothing."""
        if self.root is None:
            self.root = Node(x)
            return

        curr = self.root
        parent = None
        while curr is not None:
            if curr.key == x:
                return
            parent = curr
            if curr.key > x:
                curr = curr.left
            else:
                curr = curr.right

        new_node = Node(x)
        new_node.parent = parent
        if parent.key > x:
            parent.left = new_node
        else:
            parent.right = new_node

        curr = parent
        while curr is not None:
            curr = self._rebalance(curr)
            curr = curr.parent

    def delete(self, x):
        """Delete key x. If x is not present, do nothing. Returns nothing."""
        a = self._find(x)
        if a is None:
            return

        target = a
        if a.left is not None and a.right is not None:
            target = self._first(a.right)
            a.key = target.key

        child = target.left if target.left is not None else target.right
        p = target.parent

        if child is not None:
            child.parent = p

        if p is None:
            self.root = child
        elif target == p.left:
            p.left = child
        else:
            p.right = child

        curr = p
        while curr is not None:
            curr = self._rebalance(curr)
            curr = curr.parent

    def kth_smallest(self, k):
        """Return the k-th smallest key (1-indexed).

        Return -1 if k < 1 or k exceeds the number of keys in the tree.
        """
        curr = self.root
        if curr is None or k < 1 or k > curr.subtree_size:
            return -1
        while curr is not None:
            left_sz = self._sz(curr.left)
            if left_sz + 1 == k:
                return curr.key
            elif k <= left_sz:
                curr = curr.left
            else:
                k -= (left_sz + 1)
                curr = curr.right
        return -1

    def rank(self, x):
        """Return the number of keys strictly smaller than x.

        x need not be present in the tree.
        """
        out = 0
        curr = self.root
        while curr is not None:
            if curr.key == x:
                out += self._sz(curr.left)
                return out
            elif curr.key > x:
                curr = curr.left
            else:
                out += 1 + self._sz(curr.left)
                curr = curr.right
        return out

    def pre_order(self):
        """Return the pre-order traversal as a string.

        Each node is rendered as "(key, subtree_size)", nodes separated by
        single spaces. Return "EMPTY" if the tree is empty.
        """
        if self.root is None:
            return "EMPTY"
        out = []

        def _dfs(curr):
            if curr is None:
                return
            out.append(f"({curr.key}, {curr.subtree_size})")
            _dfs(curr.left)
            _dfs(curr.right)

        _dfs(self.root)
        return " ".join(out)



