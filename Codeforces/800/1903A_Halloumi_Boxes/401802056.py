# Codeforces: https://codeforces.com/contest/1903/A
# Problem: Halloumi Boxes
# Submission: https://codeforces.com/contest/1903/submission/401802056
# Language: Python 3
# Submitted: 2026-12-11T20:02:33.000Z
# Rating: 800
T=int(input())
for _ in range(T):
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
    if k<2:
        if arr==sorted(arr):
            print("YES")
        else:
            print("NO")
    else:
        
        print("YES")
