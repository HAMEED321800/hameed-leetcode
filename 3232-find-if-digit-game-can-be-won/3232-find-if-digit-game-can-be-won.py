class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        a1=[]
        a2=[]
        for i in range(len(nums)):
            if nums[i]>=10:
                a2.append(nums[i])
            else:
                a1.append(nums[i])
        if sum(a1)==sum(a2):
            return False
        return True