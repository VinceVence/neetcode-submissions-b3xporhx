class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # (index, temperature)
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            start = i
            while stack and stack[-1][1] < t:
                ind, temp = stack.pop()
                res[ind] = (i - ind)
            stack.append((start, t))
        return res
        