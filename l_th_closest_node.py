class MinHeap():
    def __init__(self,k=2,arr=[]):
        self.heap=arr
        self.k=k
    def enqueue(self,x):
        self.heap.append(x)
        self.HeapUp(len(self.heap)-1)
    def HeapUp(self,x):
        curr=x
        while curr!=0:
            parent=(curr-1)//self.k
            if self.heap[parent][0]>self.heap[curr][0]:
                self.heap[parent],self.heap[curr]=self.heap[curr],self.heap[parent]
            else: break
            curr=parent
    def ExtractMin(self):
        a=self.heap[0]
        self.heap[0]=self.heap[-1]
        self.heap.pop()
        self.HeapDown(0)
        return a
    def HeapDown(self,i):
        curr=i
        while curr<len(self.heap):
            m=self.minci(curr)
            if not m:
                break
            if self.heap[m][0]<self.heap[curr][0]:
                self.heap[m],self.heap[curr]=self.heap[curr],self.heap[m]
                curr=m
            else: break
    def minci(self,m):
        if self.k*m+1>=len(self.heap):
            return None
        out=self.k*m+1
        for j in range(self.k*m+2,min(self.k*m+self.k, len(self.heap)-1)+1):
            if self.heap[j][0]<self.heap[out][0]:
                out=j
        return out
     

# def mini(arr):
#     #returns idx of min elmnt
#     out=0
#     for i in range(len(arr)):
#         if arr[i][0]<arr[out][0]:
#               out=i
#     return out
    
            
# def lth_closest(A, k, l):
#     """in ith iteration, deque x=min(q) and return x as ith min, enqueue x+x.bache"""

#     q=[(A[0],0)]
#     for _ in range(l+1):
#         a=mini(q)
#         b=q.pop(a)
#         for i in range(1,k+1):
#             if k*b[1]+i<len(A) and A[k*b[1]+i]>=0:
#                 A[k*b[1]+i]+=A[b[1]]
#                 q.append((A[k*b[1]+i],k*b[1]+i))
#     return b[0]

    
            
def lth_closest(A, k, l):
    """in ith iteration, deque x=min(q) and return x as ith min, enqueue x+x.bache"""
    q=MinHeap(k)
    q.enqueue((A[0],0))
    for _ in range(l+1):
        b=q.ExtractMin()
        for i in range(1,k+1):
            if k*b[1]+i<len(A) and A[k*b[1]+i]>=0:
                A[k*b[1]+i]+=A[b[1]]
                q.enqueue((A[k*b[1]+i],k*b[1]+i))