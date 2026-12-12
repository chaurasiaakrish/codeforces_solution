# Codeforces: https://codeforces.com/contest/1901/A
# Problem: Line Trip
# Submission: https://codeforces.com/contest/1901/submission/401921066
# Language: Python 3
# Submitted: 2026-12-12T20:11:25.000Z
# Rating: 800
t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    tank_vol=a[0]
    for i in range(1,len(a)):
        tank_vol=max(tank_vol,a[i]-a[i-1])
    print(max(tank_vol,2*(abs(a[-1]-x))))
