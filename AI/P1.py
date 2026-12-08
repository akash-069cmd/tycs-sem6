graph = {
    'A' : ['B','C'],
    'B' : ['D','E'],
    'C' : ['F','G'],
    'D' : ['H','I'],
    'E' : ['J','K'],
    'F' : ['L','M'],
    'G' : ['N','O'],
    'H' : [],
    'I' : [],
    'J' : [],
    'K' : [],
    'L' : [],
    'M' : [],
    'N' : [],
    'O' : []
}

def bfs(graph,node):
    visited=[]
    queue=[]
    visited.append(node)
    queue.append(node)

    while queue:
        m=queue.pop(0)
        print(m,end="")
        for n in graph[m]:
            if n not in visited:
                visited.append(n)
                queue.append(n)


# def dfs(graph,node):
#     visited = set()
#     stack = [node]
#     print(node,end='')
#     while stack :
#         m = stack.pop()
#         # for n in graph[m]:
#         if m not in visited:
#             visited.add(m)
#             print(m,end='')
#             stack.extend(reversed(graph[m]))


def rdfs(graph,node,visited=None):
    visited = set()
    print(node)
    visited.add(node)
    for n in graph[node]:
        if n not in visited:
            rdfs(graph,n,visited)

print(graph)   
bfs(graph,"A")      
# dfs(graph,"A")       
# rdfs(graph,"A")       


