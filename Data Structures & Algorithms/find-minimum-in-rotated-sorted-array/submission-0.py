class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        curr_min = nums[0]

        while left <= right:
            mid = (left + right) // 2
            print(nums[left], nums[mid], nums[right])

            # 1. if left < right: guaranteed to be sorted
            if nums[left] < nums[right]:
                return min(nums[left], curr_min)
            
            else:
                curr_min = min(nums[mid], curr_min)
                # 2. if mid > left, 1st half is sorted
                if nums[mid] >= nums[left]:
                    left = mid + 1
                else:
                    right = mid - 1

        return curr_min

        