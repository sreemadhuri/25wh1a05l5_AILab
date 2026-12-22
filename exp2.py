
maze=[['s',0,1,0,0],[0,0,1,0,1],[1,0,0,0,0],[1,1,1,0,1],[0,0,0,0,'E']]
start=(0,0)
goal=(4,4)
directions=[(-1,0),(1,0),(0,-1),(0,1)]
def dfs(maze,start,goal):
    stack=([(start,[start])])
    visited={start}
    while stack:
        (row,col),path=stack.pop()
        if(row,col)==goal:
            return path 
        for dr,dc in directions:
            r=row+dr
            c=col+dc
            if(0<=r<5 and 0<=c<5 and maze[r][c]!=1 and(r,c) not in visited):
                visited.add((r,c))
                stack.append(((r,c),path+[(r,c)]))
    return None
path=dfs(maze,start,goal)
if path:
    print("Shortest path:")
    for position in path:
        print(position)
    print("Total rewards:",len(path)-1)
else:
    print("No path found")





        
