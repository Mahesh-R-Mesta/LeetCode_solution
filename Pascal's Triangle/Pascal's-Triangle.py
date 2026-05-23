1class Solution:
2    def generate(self, numRows: int) -> List[List[int]]:
3        if numRows == 0:
4            return []
5        prev_state: List[int] = [1]
6        result:List[List[int]] = []
7        result.append(prev_state.copy())
8        for i in range(numRows-1):
9            temp:List[int] = []
10            length = len(prev_state)
11            for pos in range(length):
12                if pos == 0:
13                    temp.append(prev_state[0])
14                if pos+1 < length:
15                    temp.append(prev_state[pos] + prev_state[pos+1])
16                if pos == length-1:
17                    temp.append(prev_state[0])
18            prev_state = temp
19            result.append(prev_state.copy())
20        return result
21            
22
23
24
25
26        