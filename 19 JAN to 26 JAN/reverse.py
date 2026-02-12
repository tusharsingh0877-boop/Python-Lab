#program 11 You are given an array of integers arr[]. You have to reverse the given array.

integer = [1,2,3,4,5,6,8,0,7]
n=len(integer)
for i in range (n//2):
    temp=integer[i]
    integer[i]=integer[n-i-1]
    integer[n-i-1]=temp
print("reversed array:" ,integer)
