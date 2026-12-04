import sys

class Node:
    def __init__(self, value, prev=None, next=None):
        self.value = value  
        self.prev = prev
        self.next = next

class DLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, x):
        new = Node(x)
        if self.size == 0:
            self.head = self.tail = new
        else:
            self.tail.next = new
            new.prev = self.tail
            self.tail = new
        self.size += 1

    def pop(self):
        if self.size == 0:
            return None
       
        curr = self.tail
        while isinstance(curr.value, Node):
            curr = curr.value
        val = curr.value

        if self.size == 1:
            self.head = self.tail = None
        else:
            self.tail.prev.next = None
            self.tail = self.tail.prev
        self.size -= 1
        return val

class LadderList:
    def __init__(self):
        self.ll = DLinkedList()
        self.lvls = [self.ll]

    def append(self, x):
        self.ll.append(x)
        n = self.ll.size
        i = 1
        while n % 2 == 0:
            lower_node = self.lvls[i-1].tail
            if i >= len(self.lvls):
                self.lvls.append(DLinkedList())
           
            self.lvls[i].append(lower_node)
            n //= 2
            i += 1

    def pop(self):
        n = self.ll.size
        out = self.ll.pop()
        i = 1
        while n > 0 and n % 2 == 0:
            if i < len(self.lvls):
                self.lvls[i].pop()
            n //= 2
            i += 1
        while len(self.lvls) > 1 and self.lvls[-1].size == 0:
            self.lvls.pop()
        return out

    def search(self, node, curr_idx, target_idx, step):
        
        if not isinstance(node.value, Node):
            while curr_idx > target_idx and node.prev:
                node = node.prev
                curr_idx -= 1
            while curr_idx < target_idx and node.next:
                node = node.next
                curr_idx += 1
            return node

        next_step = step // 2

        if node.next and (curr_idx + step) <= target_idx:
            return self.search(node.next, curr_idx + step, target_idx, step)
        else:
            return self.search(node.value, curr_idx, target_idx, next_step)

    def __getitem__(self, i):

        lvl_idx = len(self.lvls) - 1
        start_idx = (2 ** lvl_idx) - 1
        target_node = self.search(self.lvls[-1].head, start_idx, i, 2 ** lvl_idx)
        return target_node.value

    def __setitem__(self, i, x):

        lvl_idx = len(self.lvls) - 1
        start_idx = (2 ** lvl_idx) - 1
        target_node = self.search(self.lvls[-1].head, start_idx, i, 2 ** lvl_idx)

        target_node.value = x

    def __len__(self):
        return self.ll.size

def solve():
    input_data = sys.stdin.read().split()
    if not input_data: return
    idx = 0
    q = int(input_data[idx]); idx += 1
    ll = LadderList()
    out = []
    for _ in range(q):
        if idx >= len(input_data): break
        op = input_data[idx]; idx += 1
        if op == "append":
            ll.append(int(input_data[idx])); idx += 1
        elif op == "pop":
            out.append(str(ll.pop()))
        elif op == "access":
            out.append(str(ll[int(input_data[idx])])); idx += 1
        elif op == "set":
            ll[int(input_data[idx])] = int(input_data[idx + 1]); idx += 2
        elif op == "len":
            out.append(str(len(ll)))
    print("\n".join(out))

if __name__ == "__main__":
    solve()