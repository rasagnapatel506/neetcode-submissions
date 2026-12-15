class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        di={}
        for i in nums:
            di[i]=di.get(i,0)+1
        for j in di.values():
            if j>1:
                return True
        return False

        