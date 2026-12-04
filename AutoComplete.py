"""Autocomplete: a trie.

"""
from typing import List, Optional
class Node:
    def __init__(self,value=None,parent=None,children=None):
        self.value=value
        self.parent=parent
        self.children={}
        self.count=0
        self.cwazy=0
class Trie:
    def __init__(self):
        self.nodes_visited = 0   
        self.root=Node()
        # see best_completion
        # ... whatever else an empty trie needs

    # ------------------------------------------------------------ autocomplete

    def insert(self, word: str, count: int = 1) -> None:
        """Add count to word's tally, creating whatever nodes are missing."""
        curr=self.root
        for i in word:
            if i not in curr.children:
                curr.children[i] = Node(value=i, parent=curr)
            curr = curr.children[i]
        curr.count+=count
        curr.cwazy=curr.count

        while curr.parent:
            smth=curr.cwazy
            curr=curr.parent
            if curr.cwazy<smth:
                curr.cwazy=smth
        
                    
    def contains(self, word: str) -> bool:
        """True if word is one of the words in the trie."""

        curr=self.root
        for i in word:
            if i not in curr.children:
                return False
            curr=curr.children[i]
        return curr.count>0
    def rec_help_yo(self,d,acc,out):
        smth=d.keys()
        for i in smth:
            if d[i].count:
                out.append(acc+i)
            out=self.rec_help_yo(d[i].children,acc+i,out)
        return out
    def completions(self, prefix: str) -> List[str]:
        """Every word beginning with prefix, alphabetically."""
        out=[]
        curr=self.root
        for i in prefix:
            if i not in curr.children:
                return out
            curr=curr.children[i]
        if curr.count:
            out.append(prefix)
        possible=curr.children
        ttl=self.rec_help_yo(possible,prefix,out)
        ttl.sort()
        return ttl
        
        
    def delete(self, word: str) -> bool:
        """Remove word, and any node it leaves with no count and no children."""
        
        if not self.contains(word):
            return False
        curr=self.root
        for i in word:
            curr=curr.children[i]
        old=curr.count
        curr.count=0
        if curr.cwazy==old:
            new=0
            for i in curr.children.keys():
                if new<curr.children[i].cwazy:
                    new=curr.children[i].cwazy
            curr.cwazy=new
            
        # if old:
        #     curr.count=0
        #     while curr is not self.root:
        #         if curr.parent.cwazy==old:
        #             new=curr.parent.count
        #             for i in curr.parent.children.keys():
        #                 if new<curr.parent.children[i].cwazy:
        #                     new=curr.parent.children[i].cwazy
        #             curr.parent.cwazy=new
        #         curr=curr.parent
        #     return True
        while curr is not self.root and not curr.children and curr.count==0:
            del curr.parent.children[curr.value]
            if curr.parent.cwazy==old:
                new=curr.parent.count
                for i in curr.parent.children.keys():
                    if new<curr.parent.children[i].cwazy:
                        new=curr.parent.children[i].cwazy
                curr.parent.cwazy=new
            curr=curr.parent
        while curr is not self.root:
            if curr.parent.cwazy==old:
                new=curr.parent.count
                for i in curr.parent.children.keys():
                    if new<curr.parent.children[i].cwazy:
                        new=curr.parent.children[i].cwazy
                curr.parent.cwazy=new
            curr=curr.parent
        return True
        
    def rec_cheater(self,d,goal,curr,acc):
        if not d:
            return curr
        
        for i in d.keys():
            self.nodes_visited+=1
            if d[i].cwazy<goal:
                continue
            elif curr and d[i].count and curr>(acc+i):
                curr=acc+i
            elif d[i].count:
                curr=acc+i
            curr= self.rec_cheater(d[i].children,goal,curr,acc+i)
        return curr
    def best_completion(self, prefix: str) -> Optional[str]:    
        """
        The word below prefix with the largest count; ties go to the first alphabetically
        Set self.nodes_visited to 0 on entry and add 1 for each node your walk visits.
        """
        best=None
        self.nodes_visited=0
        curr=self.root
        
        for i in prefix:
            self.nodes_visited+=1
            if i not in curr.children:
                return None
            curr=curr.children[i]
        target=curr.cwazy
        if curr.count==target:
            self.nodes_visited+=1
            best=prefix
        out=self.rec_cheater(curr.children, target,best,prefix)
        return out
            
    # def rec_help_max(self,d,acc=0,out='',best=''):
    #     smth=d.keys()
    #     for i in smth:
    #         if d[i].count>acc:
    #             acc=d[i].count
    #             best=out+i
    #         elif d[i].count==acc:
    #             if best>(out+i):
    #                 best=out+i
    #         best=self.rec_help_max(d[i].children,acc,out+i,best)
    #     return best
 
    # def best_completion(self, prefix: str) -> Optional[str]:
    #     """
    #     The word below prefix with the largest count; ties go to the first alphabetically
    #     Set self.nodes_visited to 0 on entry and add 1 for each node your walk visits.
    #     """
    #     maxi=0
    #     out=''
    #     best=''
    #     curr=self.root
    #     for i in prefix:
    #         if i not in curr.children:
    #             return out
    #         curr=curr.children[i]
    #     if curr.count:
    #         maxi=curr.count
    #         best=prefix
    #     out=prefix
    #     possible=curr.children
    #     out=self.rec_help_max(possible,maxi,out,best)
    #     if out=='':
    #         return None
    #     return out 
    
    # ------------------------------------------------------------ to check your work

    def starts_with(self, prefix: str) -> bool:
        """True if at least one word in the trie begins with prefix."""
        curr=self.root
        for i in prefix:
            if i not in curr.children:
                return False
            curr=curr.children[i]
        # if curr.count:
        #     return True
        # elif curr.children:
        #     return True
        # return False
        return True
    def rec_help_count(self,d,acc):
        smth=d.keys()
        acc+=len(smth)
        for i in smth:
            acc=self.rec_help_count(d[i].children,acc)
        return acc
    def node_count(self, prefix: str = "") -> int:
        """Nodes in the subtree below prefix, counting that node; 0 if it is not there."""
        curr=self.root
        if not self.starts_with(prefix):
            return 0
        for i in prefix:
            if i not in curr.children:
                return False
            curr=curr.children[i]
        return 1 + self.rec_help_count(curr.children,0)

