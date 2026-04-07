"""Product of Array Except Self
Problem Statement: Given an array arr[] of n integers, construct a product
array res[] (of the same size) such that res[i] is equal to the product of all
elements of arr[] except arr[i].
Examples
Example 1:
Input: arr[] = [10, 3, 5, 6, 2]
Output: [180, 600, 360, 300, 900]
Explanation:
•res[0] = 3 * 5 * 6 * 2 = 180
•res[1] = 10 * 5 * 6 * 2 = 600
•res[2] = 10 * 3 * 6 * 2 = 360
•res[3] = 10 * 3 * 5 * 2 = 300
•res[4] = 10 * 3 * 5 * 6 = 900"""

arr = [10, 3, 5, 6, 2]
res=[]
for i in range(len(arr)):
    multi=1
    for j in range(len(arr)):
        if i != j:
            multi=multi*arr[j]
    res.append(multi)    

for i in range(len(res)):    
    print(res[i])