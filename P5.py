from collections import deque

graph = {
    'A':['B','C'],
    'B':['A','D'],
    'C':['A','E'],
    'D':['B','F'],
    'E':['C','F'],
    'F':['D','E']
}

q = deque([['A']])
visited = {'A'}

while q:
    path = q.popleft()
    node = path[-1]

    if node == 'F':
        print("Shortest path:",path)
        break

    for n in graph[node]:
        if n not in visited:
            visited.add(n)
            q.append(path+[n])
