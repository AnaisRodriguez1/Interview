from collections import deque
from typing import List

def canFinish(numCourses: int, prerequisites: List[List[int]]) -> bool:
    #1 PASO CONSTRUIR GRAFO
    graph=[[] for _ in range(numCourses)]
    indegree= [0]*numCourses

    for course,prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] +=1

    queue = deque([i for i in range(numCourses) if indegree[i] == 0])
    print(graph)
    print(indegree)
    print(queue)
    completed=0

    while queue:
        course = queue.popleft()
        completed+=1

        for next_course in graph[course]:
            indegree[next_course] -=1
            if indegree[next_course] == 0:
                queue.append(next_course)
    
    print(indegree)
    return completed == numCourses


numCourses = 6
prerequisites = [
    [1, 0],  # Programación 101 requiere Introducción a CS
    [2, 0],  # Estructuras de Datos requiere Introducción a CS
    [3, 1],  # Algoritmos requiere Programación 101
    [3, 2],  # Algoritmos también requiere Estructuras de Datos
    [4, 3],  # IA requiere Algoritmos
    [5, 2],
    [2, 5],  # Bases de Datos requiere Estructuras de Datos
]

print(canFinish(numCourses,prerequisites))