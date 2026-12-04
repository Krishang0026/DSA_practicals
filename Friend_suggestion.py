class SocialNetwork:
    def __init__(self, n):
        """Create a network of n people, numbered 0 to n-1, with no friendships."""
        self.n = n
        self.arr=[[0]*n for _ in range(n)]
        # TODO: set up your chosen representation of the network here.

    # You may add any helper methods you like inside this class.

    def add_friendship(self, u, v):
        """Make u and v friends. Return True if this changed the network,
        False otherwise."""
        # TODO
        if u==v or self.arr[u][v]==1:
            return False
        self.arr[u][v]=1
        self.arr[v][u]=1
        return True

    def are_friends(self, u, v):
        """Return True if u and v are friends, False otherwise."""
        # TODO
        return self.arr[u][v]==1

    def friend_count(self, u):
        """Return the number of friends u has."""
        # TODO
        return sum(self.arr[u])

    def most_popular(self):
        """Return the person with the most friends; on a tie, the smallest
        such person number."""
        # TODO
        curr=0
        maxi=self.friend_count(curr)
        for i in range(1,self.n):
            a=self.friend_count(i)
            if maxi<a:
                curr=i
                maxi=a
        return curr

    def mutual_friends(self, u, v):
        """Return the number of people who are friends with both u and v.
        Return 0 if u == v."""
        # TODO
        if u==v:
            return 0
        out=0
        for i in range(self.n):
            if self.arr[u][i]+self.arr[v][i]==2:
                out+=1
        return out
    def suggestions(self, u):
        """Return the friend suggestions for u as a list of [v, m] pairs:
        every person v who is not u, is not already a friend of u, and has
        m >= 1 mutual friends with u. Ordered by decreasing m, and by
        increasing v among equal m."""
        # TODO
        out=[]
        for i in range(self.n):
            if i==u or self.are_friends(u,i):
                continue
            a=self.mutual_friends(u,i)
            if a>=1:
                out.append([i,a])
        out.sort(key=lambda x:[-x[1],x[0]])
 
        return out
    
    def separation(self, u, v):
        """Return the degrees of separation between u and v, or -1 if they
        are not connected."""
        # TODO
        if u==v:
            return 0
        if self.arr[u][v]==1:
            return 1
        check=self.arr
        deg=1
        def mat_mlt(a1,a2,n):
            out=[[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    out[i][j] = sum(a1[i][k] * a2[k][j] for k in range(n))
            return out     
        while check[u][v]==0:
            if deg>self.n:
                return -1
            deg+=1
            check=mat_mlt(check,self.arr,self.n)
        return deg

    def triangles(self):
        """Return the number of friend circles: unordered triples of people
        who are all friends with each other."""
        # TODO
        count=0
        for i in range(self.n):
            for j in range(i+1,self.n):
                for k in range(j+1,self.n):
                    if self.arr[i][j]+self.arr[j][k]+self.arr[k][i]==3:
                        count+=1
        return count
