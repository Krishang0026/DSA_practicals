def merge(l,r):
    i,j=0,0
    out=[]
    n=len(l)
    m=len(r)
    #Loop Invariant: Before (i+j+1)th iteration, i+j smallest elements from both lists combined are sorted in acsending order in out
    while i<n and j<m:
        if l[i]>=r[j]:
            out.append(r[j])
            j+=1
        else:
            out.append(l[i])
            i+=1
    out.extend(l[i:])
    out.extend(r[j:])
    return out

def merge_sorted_lists(k,values):
    """
    Values contains concatenated sorted lists of size n. sort the entire list
    """
    if k<=1:
        return values
    l=len(values)
    m=l//k

    mid=l//2
    mid-=mid%m

    l=values[:mid]
    r=values[mid:]
    return merge(merge_sorted_lists(k//2,l),merge_sorted_lists(k-k//2,r))