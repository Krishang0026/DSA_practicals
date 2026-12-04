class Node:
    """A node of an expression tree. Do not modify this class."""

    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
ops={"+","*"}
pars={"(",")"}
def min_registers(expr):
    """
    Parameters
    ----------
    expr : str
        The specification of an expression tree. A single variable is written
        as its name; a tree with root operator o, left subtree T_l and right
        subtree T_r is written o(s_l)(s_r), where s_l and s_r are the
        specifications of T_l and T_r. For example '+(*(a)(b))(*(c)(d))'.

    Returns
    -------
    int
        The smallest number of registers on which the expression can be
        computed without ever storing an intermediate result to memory.
    """
    root=Node(expr[0])
    cur=root
    def make_bin(exp,curr=cur):
        if "(" not in exp:
            return curr
        s=0
        a=0
        for i in range(1,len(exp)):
            if exp[i]=="(":
                s+=1
            elif exp[i]==")":
                s-=1
                if s==0:
                    a=i
                    break
        a,b=exp[2:i],exp[i+2:len(exp)-1]
        curr.left=Node(a[0])
        curr.right=Node(b[0])
        make_bin(a,curr.left)
        make_bin(b,curr.right)
        return curr
    make_bin(expr, cur)
    
    def reg(node):
        if not node:
            return 0
        if not node.left and not node.right:
            return 1
        l=reg(node.left)
        r=reg(node.right)
        
        if l>=r:
            return max(l, 1 + r)
        else:
            return max(r, 1 + l)

    return reg(root)
    
    