"""
linear_probing.py -- Problem 1: linear probing with tombstones. Section 6 of the
handout gives the attributes, the counters and the rules.

Implement get, set and delete. __init__ and __len__ are given; keep them. _walk
and _rebuild are suggested helpers you may change or remove.
"""

from Hash_common import DictionaryBase, TOMBSTONE, TableFullError


class LinearProbingDict(DictionaryBase):
    KIND = "linear"

    def __init__(self, hasher, capacity=8, max_load=0.5):
        super().__init__()
        self.hasher = hasher
        self.capacity = capacity
        self.max_load = max_load
        self.slots = [None] * capacity
        self.size = 0
        self.tombstones = 0

    def __len__(self):
        return self.size

    def _walk(self, key):
        """Returns (index of key or -1, index where a new key would go or -1)."""
        i=self.hasher.index(key,self.capacity)
        curr=i
        count=0
        k=-1
        new=-1
        while count<self.capacity:
            self.stats["probes"]+=1
            if self.slots[curr] is None: 
                if new==-1:
                    new=curr
                break
            elif self.slots[curr] is TOMBSTONE:
                if new==-1:
                    new=curr
            elif self.slots[curr][0]==key:
                k=curr
                break
            curr=(curr+1)%self.capacity
            count+=1
        return k,new
    def get(self, key):
        i,j=self._walk(key)
        #i is address of same key, j is address of next empty slot
        if i!=-1:
            return self.slots[i][1]
        else:
            raise KeyError

    def set(self, key, value):
        i,j=self._walk(key)
        #i is address of same key, j is address of next empty slot
        if i!=-1:
            self.slots[i][1]=value
        elif j!=-1:
            if self.slots[j] is TOMBSTONE:
                self.tombstones-=1
            self.slots[j]=[key,value]
            self.size+=1
        else:
            raise TableFullError
        if self.max_load is not None and self.size+self.tombstones>self.max_load*self.capacity:
            if 2*self.size>self.max_load*self.capacity:
                self._rebuild(2*self.capacity)
            else:
                self._rebuild(self.capacity)

    def delete(self, key):
        i,j=self._walk(key)
        #i is address of same key, j is address of next empty slot
        if i!=-1:
            self.slots[i]=TOMBSTONE
            self.tombstones+=1
            self.size-=1
        else:
            raise KeyError


    def _rebuild(self, new_capacity):
        self.stats["resizes"]+=1
        old=self.slots
        self.slots=[None]*new_capacity
        self.capacity=new_capacity
        for i in old:
            if i is None or i is TOMBSTONE:
                continue
            else:
                self.stats["moves"]+=1
                j=self.hasher.index(i[0],self.capacity)
                if self.slots[j] is None:
                    self.slots[j]=i
                else:
                    while self.slots[j] is not None:
                        j=(j+1)%new_capacity
                    self.slots[j]=i
        self.tombstones=0
        