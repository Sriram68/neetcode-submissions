class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        visited = {}
        for i in range(len(nums)):
            visited[nums[i]] = visited.get(nums[i], 0) + 1
            if visited[nums[i]] > 1:
                return True
        return False
        