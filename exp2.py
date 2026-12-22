

def collect_rewards(graph,rewards,start):
    stack=[start]
    visited=[]
    total=0

    while stack:
        current=stack.pop()

        if current not in visited:
            visited.append(current)
            total+=rewards[current]

            print("Node:",current,"Reward:",rewards[current],"Total:",total)

            for neighbour in graph[current]:
                if neighbour not in visited:
                    stack.append(neighbour)

    return total


graph={
    'A':['B','C'],
    'B':['D'],
    'C':[],
    'D':[]
}

rewards={
    'A':2,
    'B':5,
    'C':3,
    'D':10
}

result=collect_rewards(graph,rewards,'A')
print("Total rewards collected:",result)






        
