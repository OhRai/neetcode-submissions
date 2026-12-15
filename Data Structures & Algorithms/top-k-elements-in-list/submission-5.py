class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)

        for n in nums:
            seen[n] += 1
        
        # (num, freq)
        sorted_seen = sorted(seen.items(), key=lambda x: x[1], reverse=True)

        res = []
        for i in range(k):
            res.append(sorted_seen[i][0])
        
        return res
