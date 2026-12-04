"""
chaining.py -- Problem 1: separate chaining. Section 5 of the handout gives the
attributes, the counters and the rules.

Implement get, set and delete. __init__ and __len__ are given; keep them. _find
and _resize are suggested helpers you may change or remove.
"""

from Hash_common import DictionaryBase
#buckets=[[[key1,value1],[key1,value2]], [key2,value2]]

class ChainingDict(DictionaryBase):
    KIND = "chaining"

    def __init__(self, hasher, capacity=8, max_load=1.0):
        super().__init__()
        self.hasher = hasher
        self.capacity = capacity
        self.max_load = max_load
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def __len__(self):
        return self.size

    def _find(self, bucket, key):
        """Position of key in bucket, or -1. Counts one probe per comparison."""
        for j in range(len(bucket)):
            self.stats["probes"]+=1
            if not key==bucket[j][0]:
                continue
            else: 
                return j
        return -1

    def get(self, key):
        i=self.hasher.index(key,self.capacity)
        j=self._find(self.buckets[i],key)
        if j==-1:
            raise KeyError
        return self.buckets[i][j][1]

    def set(self, key, value):
        i=self.hasher.index(key,self.capacity)
        # exists=False
        # for j in self.buckets[i]:
        #     if j[0]==key:
        #         exists=True
        #         self.buckets[i][j][1]=value
        j=self._find(self.buckets[i],key)
        
        if j==-1:
            self.buckets[i].append([key,value])
            self.size+=1
        else:
            self.buckets[i][j][1]=value
        if self.max_load is not None and self.size/self.capacity > self.max_load:
            self._resize(2*self.capacity)


    def delete(self, key):
        i=self.hasher.index(key,self.capacity)
        j=self._find(self.buckets[i],key)
        if j==-1:
            raise KeyError
        self.size-=1
        self.buckets[i].pop(j)

    def _resize(self, new_capacity):
        self.stats["resizes"]+=1
        self.capacity=new_capacity
        old=self.buckets
        self.buckets=[[] for _ in range(self.capacity)]
        for i in old:
            for j in i:
                k=self.hasher.index(j[0],self.capacity)
                self.buckets[k].append([j[0],j[1]])
                # self.set(j[0],j[1])
                self.stats["moves"]+=1


