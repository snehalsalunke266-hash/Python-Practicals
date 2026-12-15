from collections import deque

start = (0,0,0)
goal = (2,2,2)

q = deque([(start,[])])
visited = {start}

while q:
    s,path = q.popleft()

    if s == goal:
        for d,a,b in path:
            print("Move disk",d,"from",a,"to",b)
        break

    for d,a in enumerate(s):
        for b in range(3):
            if a != b and a not in s[:d] and b not in s[:d]:
                t = list(s)
                t[d] = b
                t = tuple(t)

                if t not in visited:
                    visited.add(t)
                    q.append((t,path+[(d+1,a+1,b+1)]))
