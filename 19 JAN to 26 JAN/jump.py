#program 16: Find the minimum number of jumps required to reach the last index of the array.

arr= [1, 3, 5, 8, 9, 2, 6, 7, 6, 8, 9]
max_reach=arr[0]
steps_left=arr[0]
jumps=1
n=len(arr)
for i in range(1,n-1):
    max_reach=max(max_reach,i+arr[i]) 
    steps_left -= 1
    if steps_left==0:
        jumps+=1
print("jumps required:",jumps) 