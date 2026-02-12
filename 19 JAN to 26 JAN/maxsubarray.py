#program 14: You are given an integer array arr[]. You need to find the maximum sum of a subarray (containing at least one element) in the array arr[].

sum=[2,3,-8,7,-1,2,3]
def max_subarray_sum(sum):

    max_so_far=sum[0]
    current_max=sum[0]

    for i in range(1,len(sum)):
       current_max = max(sum[i],current_max +sum[i])

       max_so_far = max(max_so_far,current_max)
    return max_so_far
sum=[2,3,-8,7,-1,2,3]
result=max_subarray_sum(sum)
print("maximum sum:",result)
