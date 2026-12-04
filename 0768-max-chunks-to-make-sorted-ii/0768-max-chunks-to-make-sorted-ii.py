class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        s = []

        for n in arr:
            m = n
            while len(s) > 0 and n < s[-1]:
                m = max(m, s.pop())
            s.append(m)

        return len(s)