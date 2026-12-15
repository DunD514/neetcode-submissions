class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count=0
        current=[]
        for i in range(len(nums)): 
            if nums[i]==1: 
                count=count+1 
            else: 
                current.append(count)
                count=0
            current.append(count)
        maxi=0

        for i in current: 
            if maxi<i: 
                maxi=i
        return maxi


                