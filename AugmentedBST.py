# =====================================================================
# 1. Node class
# =====================================================================
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None
        self.subtree_size = 1

# =====================================================================
# 2. AugmentedBST class
# =====================================================================

class AugmentedBST:
    def __init__(self):
        self.root = None

    # TODO: Implement the following methods.
    # You may add helper methods if needed, but DO NOT change the
    # signatures of the required methods below.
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
            return None
        curr=self.root
        state=None
        if curr is None:
            self.root=Node(x)
            return None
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
        
        while curr.parent is not None:
            curr=curr.parent
            curr.subtree_size-=1
            
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # a=self._find(x)
        # if a==-1:
        #     return None
        # if a.left is None or a.right is None:
        #     curr=self.root
        #     if a.left is None:
        #         only=a.right
        #     elif a.right is None:
        #         only=a.left
        #     else:
        #         only=None
        #     if curr.key==x:
        #         self.root=only
        #         curr.subtree_size-=1
        #     while True:
        #         if curr.key<x:
        #             curr.subtree_size-=1
        #             if curr.left is not None and curr.left.key==x:
        #                 curr.left=only
        #                 curr.left.parent=curr
        #                 break
        #             else:
        #                 curr=curr.left
        #         else:
        #             curr.subtree_size-=1
        #             if curr.right is not None and curr.right.key==x:
        #                 curr.right=only
        #                 curr.right.parent=curr
        #                 break
        #             else:
        #                 curr=curr.right
        # else:
        #     s=self._succ(a)
        #     if s.right is not None:
        #         # s.right.parent=s.parent
        #         # s.parent.left=s.right
                
        #         # s.left=a.left
        #         # s.right=a.right
                
        #         # if a.parent.left==a:
        #         #     a.parent.left=s
        #         # else:
        #         #     a.parent.right=s
        #         a.key=s.key
        #         if s.parent.left ==s:
        #             s.parent.left=s.right
        #             s.right.parent=s.parent
        #         else:
        #             s.parent.right=s.right
        #             s.right.parent=s.parent
        #         curr=s.parent
        #         while curr is not None:
        #             curr.subtree_size-=1
        #             curr=curr.parent
        #     else:
        #         a.key=s.key
        #         if s.parent.left ==s:
        #             s.parent.left=None
        #         else: s.parent.right=None
        #         curr=s.parent
        #         while curr is not None:
        #             curr.subtree_size-=1
        #             curr=curr.parent
                
                
            
            
            
            

    def kth_smallest(self, k):
        #there are exactly k-1 smaller terms
        curr=self.root
        if curr is None:
            return -1
        if k<1 or k>curr.subtree_size:
            return -1
        z=0
        while curr is not None:
            y=curr.left.subtree_size if curr.left is not None else 0
            if z+y==k-1:
                return curr.key
            elif z+y<k-1:
                z+=y+1
                curr=curr.right
            else:
                curr=curr.left
        return curr.key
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
    def pre_order(self,x=None):
        if self.root is None:
            return "EMPTY"
        a=True
        if x is None:
            x=self.root
            a=False
        out=""
        out+=f"({x.key}, {x.subtree_size}) "
        if x.left is not None:
            out+=self.pre_order(x.left)
        if x.right is not None:
            out+=self.pre_order(x.right)
        return out if a else out.strip()
        

# # =====================================================================
# # 1. Node class
# # =====================================================================
# class Node:
#     def __init__(self, key):
#         self.key = key
#         self.left = None
#         self.right = None
#         self.parent = None
#         self.subtree_size = 1

# # =====================================================================
# # 2. AugmentedBST class
# # =====================================================================

# class AugmentedBST:
#     def __init__(self):
#         self.root = None

#     # TODO: Implement the following methods.
#     # You may add helper methods if needed, but DO NOT change the
#     # signatures of the required methods below.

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