visited = set()

def dfs(x,y,path):
    if (x,y) in visited:
        return

    visited.add((x,y))
    path = path+[(x,y)]

    if x == 2 or y == 2:
        return path

    a = min(x,3-y)
    b = min(y,4-x)

    for i,j in [(4,y),(x,3),(0,y),(x,0),
                (x-a,y+a),(x+b,y-b)]:

        result = dfs(i,j,path)

        if result:
            return result

print("Solution:",dfs(0,0,[]))
