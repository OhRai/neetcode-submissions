class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        mid = len(numbers) // 2

        while l < r:
            curr_sum = numbers[l] + numbers[r]
            # print(curr_sum)
            if curr_sum == target:
                return [l+1, r+1]
            elif curr_sum > target:
                r -= 1
            elif curr_sum < target:
                l += 1

        return []