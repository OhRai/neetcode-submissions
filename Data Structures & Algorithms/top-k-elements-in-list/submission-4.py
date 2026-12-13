class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        for n in nums:
            seen[n] = 1 + seen.get(n, 0)

        seen = sorted(seen.items(), reverse=True, key=lambda x: x[1])   
        res = []

        for num, count in seen:
            if len(res) < k:
                res.append(num)

        return res