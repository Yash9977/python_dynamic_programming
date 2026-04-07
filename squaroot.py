n=int(input("enter:"))

ans=0
l=1
h=n
while l<=h:
    mid=(l+h)/2
    if mid*mid <= n:
        ans=mid
        low=mid+1
    else:
        high=mid-1

print(ans)       
"""

for i in range(n+1):
    if i*i >n:
        ans=i-1
        break
print(ans)
 """
    

