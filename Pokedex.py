# =====================================================================
# COL1101 -- Problem 2: The Pokedex Engine
#
# Implement the methods of Pokedex.
# Do not change any method name, parameter, or return format.
#
# Every operation must run in O(log N) worst case, where N is the number
# of Pokemon currently in the Pokedex.
#
# You may add helper methods, helper classes and extra fields. You may
# not use any module that provides an ordered or associative container
# (bisect, heapq, collections, sortedcontainers, numpy, pandas, ...).
# =====================================================================

class Node:
    def __init__(self, key, val=None):
        self.key = key
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
        self.height = 1
        self.subtree_size = 1


class AVLTree:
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

    def _find(self, key):
        curr = self.root
        while curr is not None and curr.key != key:
            if curr.key > key:
                curr = curr.left
            else:
                curr = curr.right
        return curr

    def _first(self, a=None):
        if a is None:
            a = self.root
        if a is None:
            return None
        while a.left is not None:
            a = a.left
        return a

    def _last(self, a=None):
        if a is None:
            a = self.root
        if a is None:
            return None
        while a.right is not None:
            a = a.right
        return a

    def insert(self, key, val=None):
        a = self._find(key)
        if a is not None:
            a.val = val
            return a

        if self.root is None:
            self.root = Node(key, val)
            return self.root

        curr = self.root
        parent = None
        while curr is not None:
            parent = curr
            if curr.key > key:
                curr = curr.left
            else:
                curr = curr.right

        new_node = Node(key, val)
        new_node.parent = parent
        if parent.key > key:
            parent.left = new_node
        else:
            parent.right = new_node

        curr = parent
        while curr is not None:
            curr = self._rebalance(curr)
            curr = curr.parent
        return new_node

    def delete(self, key):
        a = self._find(key)
        if a is None:
            return None

        target = a
        if a.left is not None and a.right is not None:
            target = self._first(a.right)
            a.key = target.key
            a.val = target.val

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
        return a

    def rank(self, key):
        out = 0
        curr = self.root
        while curr is not None:
            if curr.key == key:
                out += self._sz(curr.left)
                return out
            elif curr.key > key:
                curr = curr.left
            else:
                out += 1 + self._sz(curr.left)
                curr = curr.right
        return out

    def _first_greater_than(self, target):
        curr = self.root
        res = None
        while curr is not None:
            if curr.key > target:
                res = curr
                curr = curr.left
            else:
                curr = curr.right
        return res

    def _last_less_than(self, target):
        curr = self.root
        res = None
        while curr is not None:
            if curr.key < target:
                res = curr
                curr = curr.right
            else:
                curr = curr.left
        return res


class Pokedex:
    def __init__(self):
        self.id_tree = AVLTree()
        self.spa_tree = AVLTree()

    def insert(self, poke_id, spa):
        """Insert the Pokemon (poke_id, spa).

        If poke_id is already present, its entry is overwritten and the
        number of Pokemon is unchanged.
        Return 1.
        """
        a = self.id_tree._find(poke_id)
        if a is not None:
            old_spa = a.val
            self.spa_tree.delete((old_spa, poke_id))
            a.val = spa
            self.spa_tree.insert((spa, poke_id))
        else:
            self.id_tree.insert(poke_id, spa)
            self.spa_tree.insert((spa, poke_id))
        return 1

    def delete(self, poke_id):
        """Delete the Pokemon with id poke_id.

        Return 1 if it was deleted, or 0 if poke_id was not present.
        """
        a = self.id_tree._find(poke_id)
        if a is None:
            return 0
        spa = a.val
        self.id_tree.delete(poke_id)
        self.spa_tree.delete((spa, poke_id))
        return 1

    def select(self, trainer, x):
        """Run trainer's selection against an opponent with SpA = x.

        trainer is one of "Ash", "Gary", "Leon", "Tobias". The selected
        Pokemon is not removed from the Pokedex.
        Return the tuple (poke_id, spa) of the selected Pokemon, or None if
        the selection fails.
        """
        res_node = None
        if trainer == "Ash":
            res_node = self.spa_tree._first_greater_than((x, float('inf')))
        elif trainer == "Gary":
            a = self.spa_tree._first_greater_than((x, float('inf')))
            if a is not None:
                s_min = a.key[0]
                res_node = self.spa_tree._last_less_than((s_min + 1, 0))
        elif trainer == "Leon":
            max_node = self.spa_tree._last()
            if max_node is not None and max_node.key[0] > x:
                s_max = max_node.key[0]
                res_node = self.spa_tree._first_greater_than((s_max - 1, float('inf')))
        elif trainer == "Tobias":
            max_node = self.spa_tree._last()
            if max_node is not None and max_node.key[0] > x:
                res_node = max_node

        if res_node is None:
            return None
        spa, poke_id = res_node.key
        return (poke_id, spa)

    def trade(self, trainer, x, new_id, new_spa):
        """Run trainer's selection against an opponent with SpA = x; on
        success delete the selected Pokemon, then insert (new_id, new_spa).

        If the selection fails the Pokedex is left unchanged.
        Return the id of the traded-away Pokemon, or None if the selection
        fails.
        """
        res = self.select(trainer, x)
        if res is None:
            return None
        traded_id, traded_spa = res
        self.delete(traded_id)
        self.insert(new_id, new_spa)
        return traded_id

    def count(self, x):
        """Return the number of Pokemon in the Pokedex with SpA > x."""
        total = self.spa_tree._sz(self.spa_tree.root)
        le_count = self.spa_tree.rank((x + 1, 0))
        return total - le_count



# # =====================================================================
# # COL1101 -- Problem 2: The Pokedex Engine
# #
# # Implement the methods of Pokedex.
# # Do not change any method name, parameter, or return format.
# #
# # Every operation must run in O(log N) worst case, where N is the number
# # of Pokemon currently in the Pokedex.
# #
# # You may add helper methods, helper classes and extra fields. You may
# # not use any module that provides an ordered or associative container
# # (bisect, heapq, collections, sortedcontainers, numpy, pandas, ...).
# # =====================================================================
