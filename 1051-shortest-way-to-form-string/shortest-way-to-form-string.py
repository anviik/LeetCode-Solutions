class Solution:
    def shortestWay(self, source: str, target: str) -> int:
        s = 0
        t = 0
        count = 0
        sources = set(source)
        while t < len(target):
            s = 0
            while s < len(source) and t < len(target):
                if target[t] not in sources:
                    return -1
                if target[t] == source[s]:
                    t += 1
                s += 1
            count += 1
        return count
        
        
        
