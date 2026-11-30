class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # temp, i

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][-1] < temp:
                ind, tmp = stack.pop()
                res[ind] = i - ind
            stack.append((i, temp))
        return res
        