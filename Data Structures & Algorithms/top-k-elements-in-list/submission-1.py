class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = [0] * (len(nums)+1)
        arr = []
        for i in range(len(nums)):
            res[nums[i]] += 1
        for i in range(len(res)-1, -1, k):
            arr.append(res[i])
        return arr

       
        
            
