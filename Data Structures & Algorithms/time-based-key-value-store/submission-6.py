class TimeMap:

    def __init__(self):
        self.d = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.d[key].append((value, timestamp))
        
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        
        l = 0
        r = len(self.d[key]) - 1

        lst = self.d[key]

        res = ""

        while l <= r:
            m = (r + l) // 2
            if lst[m][1] <= timestamp:
                res = lst[m][0]
                l = m + 1
            else:
                r = m - 1
        return res
        
