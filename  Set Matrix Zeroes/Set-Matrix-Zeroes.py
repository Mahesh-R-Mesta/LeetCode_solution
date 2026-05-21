1class Solution:
2    # if i found a zero, keep location registry, 
3
4    def setZeroes(self, matrix: List[List[int]]) -> None:
5        zero_position_registry: List[(int,int)] = []
6        colum_zero_postion_set:set = set()
7        row_zero_postion_set:set = set()
8        for row in range(0,len(matrix)):
9            for column in range(0, len(matrix[0])):
10                if matrix[row][column] == 0:
11                     colum_zero_postion_set.add(column)
12                     row_zero_postion_set.add(row)
13        for col in colum_zero_postion_set:
14            for row in range(0,len(matrix)):
15                matrix[row][col] = 0
16        for row in row_zero_postion_set:
17            for col in range(0,len(matrix[0])):
18                matrix[row][col] = 0
19
20        return matrix
21
22                    
23
24        
25       
26
27
28