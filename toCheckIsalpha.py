
def subarray_sum_sum(arr):
    n = len(arr)
    total = 0
    for i in range(n):
        total += arr[i] * (i + 1) * (n - i)
    return total


arr = [3,-1,4]
print(subarray_sum_sum(arr)) 
#if we know that how many sub arrays in each element is coming we can solve the problem faster!!!