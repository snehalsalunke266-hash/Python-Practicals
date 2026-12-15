from heapq import heappush, heappop

start = (1,2,3,4,5,6,0,7,8)
goal = (1,2,3,4,5,6,7,8,0)

def h(s):
    return sum(a != b and a != 0
               for a,b in zip(s,goal))

q = [(h(start), 0, start, [start])]
visited = set()

while q:
    f, g, s, path = heappop(q)

    if s == goal:
        for p in path:
            print(p[:3], p[3:6], p[6:], sep="\n")
            print()
        break

    if s in visited:
        continue
    visited.add(s)

    r,c = divmod(s.index(0), 3)

    for x,y in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
        if 0 <= x < 3 and 0 <= y < 3:
            t = list(s)
            i,j = r*3+c, x*3+y
            t[i],t[j] = t[j],t[i]
            t = tuple(t)
            heappush(q,(g+1+h(t),g+1,t,path+[t]))
