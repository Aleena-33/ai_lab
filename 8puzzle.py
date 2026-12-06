from collections import deque
goal=(1,2,3,4,5,6,7,8,0)
start=tuple(map(int,input("enter 9 numbers:").split()))
q=deque([(start,[])])
visited=set()
while q :
    s, path=q.popleft()
    if s in visited:
        continue
    visited.add(s)
    if s== goal:
        path.append(s)
        break
    z=s.index(0)
    r,c = divmod(z,3)
    for dr,dc in[(-1,0),(1,0),(0,-1),(0,1)]:
        x,y = r+dr,c+dc
        if 0<=x<3 and 0<=y<3:
            p=x*3+y
            t=list(s)
            t[z],t[p]=t[p],t[z]
            t=tuple(t)
            if t not in visited :
                q.append((t,path+[s]))
else:
    path=None
if path:
    print("solution path:")
    for s in path:
        print(s[:3])
        print(s[3:6])
        print(s[6:])
        print()
    print("number of moves;",len(path)-1)
else:
    print("no solution exists")

