""" Rearrange Array Elements by Sign
Problem Statement: Given an array arr[] of size n, the task is to rearrange it
in an alternate positive and negative manner without changing the relative
order of positive and negative numbers. In case of extra positive/negative
numbers, they appear at the end of the array.
Note: The rearranged array should start with a positive number, and 0
(zero) should be considered as a positive number.
Examples:
• Input: arr[] = [1, 2, 3, -4, -1, 4] Output: arr[] = [1, -4, 2, -1, 3, 4]
• Input: arr[] = [-5, -2, 5, 2, 4, 7, 1, 8, 0, -8] Output: arr[] = [5, -5, 2, -2, 4,
-8, 7, 1, 8, 0] """
arr = [1, 2, 3, -4, -1, 4]
pos=[]
neg=[]
result=[]
for i in range(len(arr)):
    if arr[i]<0:
       neg.append(arr[i])
    else :
        pos.append(arr[i])
i = j = 0
while i < len(pos) and j < len(neg):
    result.append(pos[i])
    result.append(neg[j])
    i += 1
    j += 1
result.extend(pos[i:])
result.extend(neg[j:])

print(result)
print(pos)
print(neg)