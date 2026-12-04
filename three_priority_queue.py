from typing import List , Optional , Tuple
NUM_LEVELS = 3
class Node :
    def __init__ ( self , customer , level , next_node = None ) :
        self . customer = customer
        # customer ID
        self . level = level
        # 1 , 2 , or 3
        self . next = next_node
        # next node in the same level , or None
class Noddy:
    def __init__(self,value,next=None):
        self.value=value
        self.next=next
        
class LLQueue:
    def __init__(self,head=None,tail=None,size=0):
        self.head=head
        self.tail=tail
        self.size=size
    def enqueue(self,x):
        new=Noddy(x)
        if self.size==0:
            self.head=new
            self.tail=new
        self.tail.next=new
        self.tail=new
        self.size+=1
    def dequeue(self):
        if self.size==0:
            return -1
        a=self.head.value
        if self.size==1:
            self.head=None
            self.tail=None
            self.size-=1
            return a
        self.head=self.head.next
        self.size-=1
        return a
    def peek(self):
        if self.size==0:
            return None
        return self.head.value
        

class PriorityQueue :
    def __init__ ( self ) :
        self.a=LLQueue()
        self.b=LLQueue()
        self.c=LLQueue()
        self.l=[self.a,self.b,self.c]
        self.count=0

    def is_empty ( self ) :
        return self.count == 0

    def size ( self ) :
        return self.count
    
    def insert ( self , customer , level ) :
        # append a new node at the back of level ’s chain ; count += 1
        self.l[level-1].enqueue(customer)
        self.count+=1
    
    def peek ( self ) :
        # front customer of the lowest - numbered non - empty level , else -1
        for i in range(3):
            if self.l[i].size!=0:
                return self.l[i].peek()
        return -1


    def extract ( self ) :
        # remove and return that customer ( count -= 1) , else -1
        for i in range(3):
            if self.l[i].size!=0:
                a=self.l[i].dequeue()
                self.count-=1
                return a
        return -1
    
    def to_list ( self ) :
        # every waiting request as ( customer , level ) pairs in serve order :
        # all of level 1 front - to - back , then level 2 , then level 3;
        # the chains are left unchanged . Returns [] when empty .
        out=[]
        for i in range(3):
            for j in range(self.l[i].size):
                out.append((self.l[i].customer, i+1))
        return out

def run ( state , operation ) :
    # apply one operation ; return ( state , output ) where output is the integer
    # the op appends or None . The returned state is the same object as state .
    a=operation[0]
    output=None
    if a==1:
        state.insert(operation[1],operation[2])
    if a==2:
        output=state.peek()
    if a==3:
        output=state.extract()
    if a==4:
        output=state.size()
    return state,output