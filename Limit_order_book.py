# import sys
import sys
sys.setrecursionlimit(200000)

# -----------------------------------------------------------------
# 1. Base BST Classes (from Problem 1)
# Feel free to modify these classes to support your 2D Order Book.
# -----------------------------------------------------------------
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.subtree_size = 1
        self.tree=AugmentedBST()

class AugmentedBST:
    def __init__(self):
        self.root = None
    def _find(self,x):
        curr=self.root
        while curr is not None and curr.key!=x:
            if curr.key>x:
                curr=curr.left
            else:
                curr=curr.right
        if curr is None:
                return -1
        return curr
    
    def _inorder(self,curr):
        out=[]
        if curr.left is not None:
            out.extend(self._inorder(curr.left))
        out.append(curr.key)
        if curr.right is not None:
            out.extend(self._inorder(curr.right))
        return out
            
    def insert(self, x):
        a=self._find(x)
        if a!=-1:
            return a
        curr=self.root
        state=None
        if curr is None:
            self.root=Node(x)
            return self.root
        while True:
            if curr.key>x:
                curr.subtree_size+=1
                if curr.left is not None:
                    curr=curr.left
                else:
                    state=curr
                    d=True
                    break
            else:
                curr.subtree_size+=1
                if curr.right is not None:
                    curr=curr.right
                else:
                    state=curr
                    d=False
                    break
        if state is not None:
            if d:
                state.left=Node(x)
                curr=state.left
                curr.parent=state
            else:
                state.right=Node(x)
                curr=state.right
                curr.parent=state  
        return curr
    def _first(self,a):
        if a.left is None:
            return a
        return self._first(a.left)
    def _succ(self,a):
        if a.right is not None:
            return self._first(a.right)
        else:
            curr=a
            while curr.parent is not None and curr==curr.parent.right:
                curr=curr.parent
            return curr.parent

    def delete(self, x):
        a=self._find(x)
        if a==-1:
            return None
        curr=a
        if a.left is None and a.right is None:
            if a.parent is None:
                self.root=None
            elif a==a.parent.left:
                a.parent.left=None
            else:
                a.parent.right=None
        elif a.right is None:
            if a.parent is None:
                self.root=a.left
                a.left.parent=None
            elif a==a.parent.left:
                a.parent.left=a.left
                a.left.parent=a.parent
            else:
                a.parent.right=a.left
                a.left.parent=a.parent
        elif a.left is None:
            if a.parent is None:
                self.root=a.right
                a.right.parent=None
            elif a==a.parent.right:
                a.parent.right=a.right
                a.right.parent=a.parent
            else:
                a.parent.left=a.right
                a.right.parent=a.parent
        else:
            b=self._succ(a)
            
            if b is None:
                if a==a.parent.left:
                    a.parent.left=None
                else: a.parent.right=None
            else:
                curr=b
                if b.parent is not None:
                    if b==b.parent.left:
                        b.parent.left=b.right
                        if b.right is not None:
                            b.right.parent=b.parent
                    else: 
                        b.parent.right=b.right
                        if b.right is not None:
                            b.right.parent=b.parent
                a.key=b.key
                a.tree=b.tree
        while curr.parent is not None:
            curr=curr.parent
            curr.subtree_size-=1
           
            

    def kth_smallest(self, k):
        curr=self.root
        if curr is None:
            return -1
        if k<1 or k>curr.subtree_size:
            return -1
        z=0
        while curr is not None:
            y=curr.left.subtree_size if curr.left is not None else 0
            if z+y==k-1:
                return curr
            elif z+y<k-1:
                z+=y+1
                curr=curr.right
            else:
                curr=curr.left
        return curr
    def rank(self, x):
        out=0
        curr=self.root
        while curr is not None:
            if curr.key==x:
                if curr.left is not None:
                    out+=curr.left.subtree_size
                return out
            elif curr.key>x:
                curr=curr.left
            else:
                out+=1
                if curr.left is not None:
                    out+=curr.left.subtree_size
                curr=curr.right
        return out
    def in_order(self,x=None,out=None):
        if out is None:
            out=[]
        if x is None:
            x=self.root
        if self.root is None:
            return out
        
    
        
        if x.left is not None:
            out=self.in_order(x.left,out)
        out.append((x.key, x.tree))
        if x.right is not None:
            out=self.in_order(x.right,out)
        return out
        

# -----------------------------------------------------------------
# 2. Limit Order Book Class
# DO NOT change the function signatures (names, parameters) of the
# required methods below. You may add helper methods if needed.
# -----------------------------------------------------------------
class LimitOrderBook:
    def __init__(self):
        self.bst=AugmentedBST()

    # TODO: Implement the following methods

    def insert_limit_order(self, price, timestamp):
        a=self.bst._find(price)
        if a!=-1:
            a.tree.insert(timestamp)
            return None
        a=self.bst.insert(price)
        a.tree.insert(timestamp)
            
            

    def execute_market_order(self, quantity):
        i=0
        while i<quantity and self.bst.root is not None:
            a=self.bst.kth_smallest(self.bst.root.subtree_size)
            if a==-1:
                return None
            b=a.tree.kth_smallest(1)
            if b==-1:
                return None
            a.tree.delete(b.key)
            if a.tree.root is None:
                self.bst.delete(a.key)
            i+=1
    # def _bin_search(self,x,l,state):
    #     n=len(l)
    #     low=0
    #     high=n
    #     mid=n//2
    #     if state==False:
    #         while low<high:
    #             mid=(low+high)//2
    #             if x<l[mid][0]:
    #                 high=mid-1
    #             else:
    #                 low=mid
    #             if mid==(low+high)//2:
    #                 return low
    #     else:
    #         while low<high:
    #             mid=(low+high)//2
    #             if x>l[mid][0]:
    #                 low=mid+1
    #             else:
    #                 high=mid
    #             if mid==(low+high)//2:
    #                 return high
    #     return mid
    
    
    def query_liquidity(self, p_low, p_high, t_start, t_end):
        def _query_helper(node):
            if node is None:
                return 0
            total = 0
            if p_low <= node.key <= p_high:
                total += node.tree.rank(t_end + 1) - node.tree.rank(t_start)
            if node.key > p_low:
                total += _query_helper(node.left)
            if node.key < p_high:
                total += _query_helper(node.right)
            return total
            
        return _query_helper(self.bst.root)
        # out=0
        # a=self.bst.in_order()
        # b=self._bin_search(p_low, a,False)
        # c=self._bin_search(p_high, a, True)
        # a=a[b:c+1]
        # for i in a:
        #     f=i[1].in_order()
        #     d=self._bin_search(t_start,f,False)
        #     e=self._bin_search(t_end,f,True)
        #     out+=e-d+1
        # return out
    def get_active_prices(self):
        if self.bst.root is None:
            return "EMPTY"
        a=self.bst.in_order()
        out=""
        for b in a: 
            out+=str(b[0])+" "
        return out.strip()
            

    def get_active_timestamps(self, price):
        a=self.bst._find(price)
        if a==-1:
            return "EMPTY"
        b=a.tree.in_order()
        out=""
        for c in b:
            out+=str(c[0])+" " 
        return out.strip()

# =====================================================================
# DO NOT MODIFY THIS BLOCK (I/O Driver)
# =====================================================================
def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    Q = int(data[0])
    lob = LimitOrderBook()

    idx = 1
    for _ in range(Q):
        op = data[idx]
        if op == 'I':
            price = int(data[idx+1])
            timestamp = int(data[idx+2])
            lob.insert_limit_order(price, timestamp)
            idx += 3
        elif op == 'M':
            qty = int(data[idx+1])
            lob.execute_market_order(qty)
            idx += 2
        elif op == 'Q':
            p_low = int(data[idx+1])
            p_high = int(data[idx+2])
            t_start = int(data[idx+3])
            t_end = int(data[idx+4])
            print(lob.query_liquidity(p_low, p_high, t_start, t_end))
            idx += 5
        elif op == 'B':
            print(lob.get_active_prices())
            idx += 1
        elif op == 'O':
            price = int(data[idx+1])
            print(lob.get_active_timestamps(price))
            idx += 2

if __name__ == "__main__":
    solve()


# sys.setrecursionlimit(200000)

# # -----------------------------------------------------------------
# # 1. Base BST Classes (from Problem 1)
# # Feel free to modify these classes to support your 2D Order Book.
# # -----------------------------------------------------------------
# class Node:
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None
#         self.parent = None
#         self.subtree_size = 1

# class AugmentedBST:
#     def __init__(self):
#         self.root = None

#     def insert(self, x):
#         pass

#     def delete(self, x):
#         pass

#     def kth_smallest(self, k):
#         pass

#     def rank(self, x):
#         pass

#     def pre_order(self):
#         pass

# # -----------------------------------------------------------------
# # 2. Limit Order Book Class
# # DO NOT change the function signatures (names, parameters) of the
# # required methods below. You may add helper methods if needed.
# # -----------------------------------------------------------------
# class LimitOrderBook:
#     def __init__(self):
#         pass

#     # TODO: Implement the following methods

#     def insert_limit_order(self, price, timestamp):
#         pass

#     def execute_market_order(self, quantity):
#         pass

#     def query_liquidity(self, p_low, p_high, t_start, t_end):
#         pass

#     def get_active_prices(self):
#         pass

#     def get_active_timestamps(self, price):
#         pass

# # =====================================================================
# # DO NOT MODIFY THIS BLOCK (I/O Driver)
# # =====================================================================
# def solve():
#     data = sys.stdin.read().split()
#     if not data:
#         return

#     Q = int(data[0])
#     lob = LimitOrderBook()

#     idx = 1
#     for _ in range(Q):
#         op = data[idx]
#         if op == 'I':
#             price = int(data[idx+1])
#             timestamp = int(data[idx+2])
#             lob.insert_limit_order(price, timestamp)
#             idx += 3
#         elif op == 'M':
#             qty = int(data[idx+1])
#             lob.execute_market_order(qty)
#             idx += 2
#         elif op == 'Q':
#             p_low = int(data[idx+1])
#             p_high = int(data[idx+2])
#             t_start = int(data[idx+3])
#             t_end = int(data[idx+4])
#             print(lob.query_liquidity(p_low, p_high, t_start, t_end))
#             idx += 5
#         elif op == 'B':
#             print(lob.get_active_prices())
#             idx += 1
#         elif op == 'O':
#             price = int(data[idx+1])
#             print(lob.get_active_timestamps(price))
#             idx += 2

# if __name__ == "__main__":
#     solve()