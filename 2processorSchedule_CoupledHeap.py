"""
Coupled Heap for 2-Processor Scheduling.
"""

class CoupledHeap:
    """
    A heap over two independent priority axes, X and Y.

    Elements are (id, x_pri, y_pri). Priorities are numbers (ints or floats); larger
    means higher priority. On a tie, the larger id wins, on both axes.
    """

    def __init__(self):
        self.x=[]
        self.y=[]

    def reversex(self, i):
        return (self.x[i][0][1], self.x[i][0][0])

    def reversey(self, i):
        return (self.y[i][0][1], self.y[i][0][0])
    def isEmpty(self):
        return len(self.x)==0

    # -------- Do not change the following functions' names, signatures --------

    def enqueue(self, id, x_pri, y_pri):
        """Insert an element. O(log n) worst case."""
        self.x.append([(id,x_pri),len(self.y)])
        self.y.append([(id,y_pri),len(self.x)-1])
        #HeapUp in X
        curr=len(self.x)-1
        while curr!=0:
            par=(curr-1)//2
            if self.reversex(par)<self.reversex(curr):
                self.y[self.x[curr][1]][1]=par
                self.y[self.x[par][1]][1]=curr
                self.x[curr],self.x[par]=self.x[par],self.x[curr]
            else: break
            curr=par
        #HeapUp in Y
        curr=len(self.y)-1
        while curr!=0:
            par=(curr-1)//2
            if self.reversey(par)<self.reversey(curr):
                self.x[self.y[curr][1]][1]=par
                self.x[self.y[par][1]][1]=curr
                self.y[curr],self.y[par]=self.y[par],self.y[curr]
            else: break
            curr=par

    def peekMaxX(self):
        """Max X-priority element as (id, x_pri, y_pri); None if empty. O(1)."""
        if not self.x:
            return None
        a,b=self.x[0][0]
        c=self.y[self.x[0][1]][0][1]
        return (a,b,c)

    def peekMaxY(self):
        """Max Y-priority element as (id, x_pri, y_pri); None if empty. O(1)."""
        if not self.y:
            return None
        a,c=self.y[0][0]
        b=self.x[self.y[0][1]][0][1]
        return (a,b,c)

    def extractMaxX(self):
        """
        Remove and return the max X-priority element as (id, x_pri, y_pri),
        or None if empty. O(log n) worst case.
        """
        if not self.x:
            return None
        a=self.peekMaxX()
        b=self.x[0][1]
        if len(self.x)==1:
            self.x.pop()
            self.y.pop()
            return a
        self.x[0]=self.x.pop()
        self.y[self.x[0][1]][1] = 0
        #HeapDown in X
        i=0
        while i<len(self.x):
            m=2*i+1
            n=2*i+2
            if n<len(self.x):
                if self.reversex(m)>self.reversex(n):
                    maxi=m
                else:
                    maxi=n
            elif m<len(self.x):maxi=m
            else: break
            if self.reversex(i)<self.reversex(maxi):
                self.y[self.x[i][1]][1]=maxi
                self.y[self.x[maxi][1]][1]=i
                self.x[i],self.x[maxi]=self.x[maxi],self.x[i]
            else: break
            i=maxi
        if len(self.y)==b+1:
            self.y.pop()
            return a
        self.y[b]=self.y.pop()
        self.x[self.y[b][1]][1]=b
        if b==0 or self.reversey(b)<=self.reversey((b-1)//2):
            #HeapDown in Y
            i=b
            while i<len(self.y):
                m=2*i+1
                n=2*i+2
                if n<len(self.y):
                    if self.reversey(m)>self.reversey(n):
                        maxi=m
                    else:
                        maxi=n
                elif m<len(self.y): maxi=m
                else: break
            
                if self.reversey(i)<self.reversey(maxi):
                    self.x[self.y[i][1]][1]=maxi
                    self.x[self.y[maxi][1]][1]=i
                    self.y[i],self.y[maxi]=self.y[maxi],self.y[i]
                else: break
                i=maxi
        else:
            #HeapUp in Y
            curr=b
            while curr!=0:
                par=(curr-1)//2
                if self.reversey(par)<self.reversey(curr):
                    self.x[self.y[curr][1]][1]=par
                    self.x[self.y[par][1]][1]=curr
                    self.y[curr],self.y[par]=self.y[par],self.y[curr]
                else: break
                curr=par
            
        return a

    def extractMaxY(self):
        """
        Remove and return the max Y-priority element as (id, x_pri, y_pri),
        or None if empty. O(log n) worst case.
        """
        if not self.y:
            return None
        a=self.peekMaxY()
        b=self.y[0][1]
        
        if len(self.x)==1:
            self.x.pop()
            self.y.pop()
            return a
        self.y[0]=self.y.pop()
        self.x[self.y[0][1]][1] = 0
        #HeapDown in Y
        i=0
        while i<len(self.y):
            m=2*i+1
            n=2*i+2
            if n<len(self.y):
                if self.reversey(m)>self.reversey(n):
                    maxi=m
                else:
                    maxi=n
            elif m<len(self.y):maxi=m
            else: break
            if self.reversey(i)<self.reversey(maxi):
                self.x[self.y[i][1]][1]=maxi
                self.x[self.y[maxi][1]][1]=i
                self.y[i],self.y[maxi]=self.y[maxi],self.y[i]
            else: break
            i=maxi
        if len(self.x)==b+1:
            self.x.pop()
            return a
        self.x[b]=self.x.pop()
        self.y[self.x[b][1]][1]=b
        if b==0 or self.reversex(b)<=self.reversex((b-1)//2):
            #HeapDown in X
            i=b
            while i<len(self.x):
                m=2*i+1
                n=2*i+2
                if n<len(self.x):
                    if self.reversex(m)>self.reversex(n):
                        maxi=m
                    else:
                        maxi=n
                elif m<len(self.x): maxi=m
                else: break
            
                if self.reversex(i)<self.reversex(maxi):
                    self.y[self.x[i][1]][1]=maxi
                    self.y[self.x[maxi][1]][1]=i
                    self.x[i],self.x[maxi]=self.x[maxi],self.x[i]
                else: break
                i=maxi
        else:
            #HeapUp in X
            curr=b
            while curr!=0:
                par=(curr-1)//2
                if self.reversex(par)<self.reversex(curr):
                    self.y[self.x[curr][1]][1]=par
                    self.y[self.x[par][1]][1]=curr
                    self.x[curr],self.x[par]=self.x[par],self.x[curr]
                else: break
                curr=par
            
        return a

            




def solve_scheduling(jobs):
    """
    Simulate the two processors and return (total_profit, total_waiting_time).

    jobs: list of (t_i, t0_i, t1_i, p0_i, p1_i), sorted by arrival time t_i.

    Target: O(N log N) time, O(N) space.
    """
    if not jobs:
        return (0,0)
    n=len(jobs)
    def maker(i):
        #call f(*maker(index))
        job_id=n-i
        x_pri=jobs[i][-2]/jobs[i][1]
        y_pri=jobs[i][-1]/jobs[i][2]
        return job_id,x_pri,y_pri
    curr=jobs[0][0]
    i=0
    tx=0
    ty=0
    s=CoupledHeap()
    profit=0
    wait=0
    stateA=False
    stateB=False
    while i<len(jobs) or not s.isEmpty():
        while i<len(jobs) and jobs[i][0]<=curr:
            s.enqueue(*maker(i))
            i+=1
        if tx<=curr:
            a=s.extractMaxX()
            
            if a:
                tx=curr+jobs[-1*a[0]][1]
                profit+=jobs[-1*a[0]][-2]
                wait+=curr-jobs[-1*a[0]][0]
                stateA=True
            else: stateA=False
        if ty<=curr:
            b=s.extractMaxY()
            if b:
                ty=curr+jobs[-1*b[0]][2]
                profit+=jobs[-1*b[0]][-1]
                wait+=curr-jobs[-1*b[0]][0]
                stateB=True
            else: stateB=False
        # curr=min(jobs[i][0] if i < len(jobs) else float("inf"), tx if stateA else float("inf"), ty if stateB else float("inf"))
        p,q,r=jobs[i][0] if i < len(jobs) else float("inf"), tx if stateA else float("inf"), ty if stateB else float("inf")
        curr=p
        if q<curr:
            curr=q
        if r<curr:
            curr=r
    return (profit,wait)
        
    