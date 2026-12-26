N = int(input())
arr = list(map(int,input().split()))
s = int(input())

count = 0

for i in range(N):
    if arr[i] == s:
        count = count+1
        
print(count)