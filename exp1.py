from collections import deque
maze=[['S',0,1,0,0],[0,0,1,0,1],[1,0,0,0,0],[1,1,1,0,1],[0,0,0,0,'E']]
start=(0,0)
goal=(4,4)
directions=[(-1,0),(1,0),(0,-1),(0,1)]
def bfs(maze,start,goal):
    queue=deque([(start,[start])])
    visited={start}
    while queue:
        (row,col),path=queue.popleft()
        if (row,col)==goal:
            return path
        for dr,dc in directions:
            r=row+dr
            c=col+dc
            if (0<=r<5 and 0<=c<5 and maze[r][c]!=1 and (r,c) not in visited):
                visited.add((r,c))
                queue.append(((r,c),path+[(r,c)]))
    return None
path=bfs(maze,start,goal)
if path:
    print("Shortest Path:")
    for position in path:
        print(position)
    print("Total Cost:",len(path)-1)
else:
    print("No path found")


















