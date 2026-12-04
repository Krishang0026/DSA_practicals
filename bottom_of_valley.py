def smallest_element(A):
    n = len(A)
    if n == 1:
        return A[0]
    low = 0
    high = n - 1
    # Loop Invariant: Before i'th iteration, the index of bottom of the valley lies in the range [low,high]
    while low < high:
        mid = (low + high) // 2
        if A[mid]>A[mid+1]:
            low=mid+1
        else:
            high=mid
    
    return A[low]