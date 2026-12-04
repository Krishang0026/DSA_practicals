from queue import Queue
class BottleneckGraph:
    def __init__(self, n, edges):
        """n: number of vertices (labelled 0 to n-1).
        edges: list of (u, v, w) tuples, one per undirected edge.
        Store whatever you need to answer min_bottleneck queries.
        Must run in O(n + m) time."""
        # TODO: implement
        self.n=n
        self.edges=edges
        self.graph=self._make(n,edges)
    def _make(self,n,edges):
        arr=[[] for i in range(n)]
        for i,j,k in edges:
            arr[i].append((j,k))
            arr[j].append((i,k))
        return arr
    
    def bfs(self,start,end,constraint=float('inf')):
        visited=[None]*self.n
        cost=0
        q=Queue()
        q.put((start,0))
        while visited[end] is None and not q.empty():
            curr=q.get()
            visited[curr[0]]=1
            weight=curr[-1]
            cost=max(weight,cost) if weight<=constraint else cost
            for i in self.graph[curr[0]]:
                if visited[i[0]] is not None:
                    continue
                if i[-1]>constraint:
                    continue
                else:
                    visited[i[0]]=1
                    q.put(i)
        if visited[end] is None:
            return -1
        return cost            
                    

    def min_bottleneck(self, s, t):
        """Return the bottleneck cost from s to t: the smallest possible
        maximum edge weight over all paths from s to t.
        Return 0 if s == t and -1 if no path exists.
        Must run in O((n + m) log n) time."""
        # TODO: implement
        
        if s==t:
            return 0
        self.edges.sort(key= lambda x: x[2])
        m=len(self.edges)
        if m==0:
            return -1
        low=0
        curr=self.bfs(s,t,self.edges[m-1][2])
        if curr==-1:
            return -1
        high=m-1
        while high>low:
            mid=(low+high)//2
            curr=self.bfs(s,t,self.edges[mid][2])
            if curr==-1:
                low=mid+1
            else:
                high=mid
        return self.edges[low][2]
        
        