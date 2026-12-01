class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (temp, idx)
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                old_t, old_i = stack.pop()
                res[old_i] = i - old_i
            stack.append((t, i))
        
        return res