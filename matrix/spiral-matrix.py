from typing import List

matrix = [[1,2,3],[4,5,6],[7,8,9]]

def spiralOrder(matrix: List[List[int]]) -> List[int]:

    if not matrix:
        return []
    
    result = []

    #limites
    top = 0
    left = 0
    bottom = len(matrix)-1
    right = len(matrix[0])-1

    while top <= bottom and left <= right:
        #Ir a la derecha (primera linea)
        for col in range(left,right+1):
            result.append(matrix[top][col])
        top+=1

        for row in range(top,bottom+1):
            result.append(matrix[row][right])
        right-=1

        if top <= bottom:
            for col in range(right, left-1,-1):
                result.append(matrix[bottom][col])
            bottom -=1
        if left <= right:
            for row in range(bottom,top -1, -1):
                result.append(matrix[row][left])
            left+=1
    return result

print(spiralOrder(matrix))