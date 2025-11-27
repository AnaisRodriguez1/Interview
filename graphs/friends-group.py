from collections import deque

n = 5
friends = [[0,1], [1,2], [3,4]]
def num_grupos_amigos(n, friends):
    graph = [[] for _ in range(n)]

    for a,b in friends:
        graph[a].append(b)
        graph[b].append(a)

    visited = [False] * n
    group=0

    def bfs(start):
        q = deque([start])
        visited[start] = True

        while q:
            person = q.popleft()
            for friend in graph[person]:
                if not visited[friend]:
                    visited[friend]=True
                    q.append(friend)
    
    for i in range(n):
        if not visited[i]:
            bfs(i)
            group+=1
    return group

print(num_grupos_amigos(n,friends))