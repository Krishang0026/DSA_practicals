"""
cuckoo.py -- Problem 2: cuckoo hashing with two tables and rehashing. Section 4
of the handout gives the attributes, the counters and the rules.

Implement get, set and delete. __init__, __len__ and MAX_ATTEMPTS are given;
keep them. _locate, _place, _entries and _rebuild are suggested helpers you may
change or remove.
"""


from cuckoo_Common import DictionaryBase, RehashError

MAX_ATTEMPTS = 10


class CuckooDict(DictionaryBase):
    KIND = "cuckoo"

    def __init__(self, h0, h1, capacity=8, max_load=0.4, max_kicks=16):
        super().__init__()
        self.hashers = [h0, h1]
        self.capacity = capacity
        self.max_load = max_load
        self.max_kicks = max_kicks
        self.tables = [[None] * capacity, [None] * capacity]
        self.size = 0

    def __len__(self):
        return self.size

    def _locate(self, key):
        """(t, i) where key lives, or None. One probe per slot examined."""
        i=self.hashers[0].index(key,self.capacity)
        j=self.hashers[1].index(key,self.capacity)
        
        if self.tables[0][i] is not None and self.tables[0][i][0]==key:
            self.stats["probes"]+=1
            return (0,i)
        elif self.tables[1][j] is not None and self.tables[1][j][0]==key:
            self.stats["probes"]+=2
            return (1,j)
        else:
            self.stats["probes"]+=2
            return None

    def get(self, key):
        a=self._locate(key)
        if not a:
            raise KeyError
        else:
            return self.tables[a[0]][a[1]][1]

    def set(self, key, value):
        a=self._locate(key)
        if a is not None:
            self.tables[a[0]][a[1]][1]=value
        else:
            c=self._place([key,value],self.tables,self.capacity,self.hashers)
            self.size+=1
            if c is not None:
                self._rebuild(self._entries()+[c], self.capacity,[i.next_hasher() for i in self.hashers])
                self.stats["rehashes"]+=1
            if self.max_load is not None and self.size>self.max_load*2*self.capacity:
                self._rebuild(self._entries(), 2*self.capacity,self.hashers)
                self.stats["resizes"]+=1
            

    def delete(self, key):
        a=self._locate(key)
        if a is None:
            raise KeyError
        self.tables[a[0]][a[1]]=None
        self.size-=1 

    def _place(self, entry, tables, capacity, hashers, count=0,k=0):
        """Eviction loop. Returns None on success, or the entry left in hand."""
        if count>=self.max_kicks:
            return entry
        i=hashers[k].index(entry[0],capacity)
        if tables[k][i] is None:
            tables[k][i]=entry
            return None
        else:
            self.stats["kicks"]+=1
            a=tables[k][i]
            tables[k][i]=entry
            return self._place(a,tables,capacity,hashers,count+1,1-k)

    def _entries(self):
        """All stored entries: T0 slots in order, then T1 slots in order."""
        out=[]
        for i in self.tables:
            for j in i:
                if j is not None:
                    out.append(j)
        return out

    def _rebuild(self, entries, capacity, hashers, resize=True,count=0):
        
        if count>MAX_ATTEMPTS:
            raise RehashError
        else:
            curr_capacity=capacity
            curr_tables=[[None]*capacity, [None]*capacity]
            curr_hashers=hashers
            curr_moves=0
            for i in entries:
                self.stats["moves"]+=1
                a=self._placehelper(i,curr_tables,curr_capacity,curr_hashers)
                if a is not None:
                    self.stats["rehashes"]+=1
                    return self._rebuild(entries, curr_capacity*2,[i.next_hasher() for i in curr_hashers],True,count+1)
            self.tables=curr_tables
            self.capacity=curr_capacity
            self.hashers=curr_hashers
    def _placehelper(self,entry,tables,capacity,hashers,count=0,k=0):
        if count>=self.max_kicks:
            return entry
        i=hashers[k].index(entry[0],capacity)
        if tables[k][i] is None:
            tables[k][i]=entry
        else:
            a=tables[k][i]
            tables[k][i]=entry
            return self._placehelper(a,tables,capacity,hashers,count+1,1-k)
