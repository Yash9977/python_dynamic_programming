"""Example 1:
Input: arr[] = [2, 2, 2, 2, 2]
Output: [2]
Explanation: All the elements are 2, so only one instance of 2 is kept.
Example 2:
Input: arr[] = [1, 2, 2, 3, 4, 4, 4, 5, 5]
Output: [1, 2, 3, 4, 5]
Explanation: All distinct elements are extracted and placed at the beginning
in sorted order.
code:-
a=[1, 2, 2, 3, 4, 4, 4, 5, 5]
#a=[2, 2, 2, 2, 2]
b=[]

for i in range(len(a)-1):
    if a[i] != a[i + 1]:
        b.append(a[i])

b.append(a[i])        

for i in range(len(b)) :
    print(b[i],end="")        
"""

"""Leaders in an array
Problem Statement : Given an array arr[] of size n, the task is to find all the
Leaders in the array. An element is a Leader if it is greater than or equal to
all the elements to its right side.
Note: The rightmost element is always a leader.
Examples
Example 1:
Input: arr[] = [16, 17, 4, 3, 5, 2]
Output: [17, 5, 2]
Explanation:
•17 is greater than all the elements to its right [4, 3, 5, 2], so it is a leader.
•5 is greater than all the elements to its right [2], so it is a leader.
•2 has no elements to its right, so it is a leader.
arr = [16, 17, 4, 3, 5, 2]
out=[]
for i in range (len(arr)):
    flag=True
    for j in range(i+1,len(arr)):
        if arr[i]<arr[j]:
            out.append(arr[j])
            flag=False
            break
if flag :
    out.append(arr[i])
for i in range(len(out)):
    print(out[i])
"""
