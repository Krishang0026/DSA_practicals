def bin_search(l,target):
    low=0
    n=len(l)
    high=n-1
    out=-1
    while low<=high:
        mid=(low+high)//2
        if l[mid]<=target:
            low=mid+1
        else:
            out=mid
            high=mid-1
    return out

def merge(l1,l2,c,k):
    n, m = len(l1), len(l2)
    i, j = 0, 0
    out = []
    for b in range(m):
        d = bin_search(l1, k * l2[b])
        if d!=-1:
            c+=n-d
        else:
            pass
    while i <= n and j <= m:
        if i == n:
            out.extend(l2[j:])
            break
        elif j == m:
            out.extend(l1[i:])
            break
        elif l1[i] >= l2[j]:
            out.append(l2[j])
            j += 1
        else:
            out.append(l1[i])
            i += 1
    return out, c
def sort_and_count(A, k):
    n = len(A)
    if n <= 1:
        return list(A), 0
    mid = n // 2
    left_sorted, left_count = sort_and_count(A[:mid], k)
    right_sorted, right_count = sort_and_count(A[mid:], k)
    return merge(left_sorted, right_sorted, left_count+right_count,k)