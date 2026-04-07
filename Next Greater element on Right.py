"""Next Greater element on
Right
4,2,5,17,12,2

5,5,17,-1,-1,-1
sol_1:
arr=[4,2,5,17,12,2]
res=[-1]*len(arr)
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
       if arr[j] > arr[i]:
            res[i] = arr[j]
            break
print(res)       
"""
arr=[4,2,5,17,12,2]
stack=[]
res=[-1]*len(arr)
for i in range(len(arr)-1,-1,-1):
    # Remove smaller elements
    while stack and stack[-1] <= arr[i]:
        stack.pop()

    # If stack not empty → answer
    if stack:
        res[i] = stack[-1]

    # Push current element
    stack.append(arr[i])

print(res)