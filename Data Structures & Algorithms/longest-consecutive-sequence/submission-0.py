class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        large=0
        for i in nums:
            if i-1 not in s:
                cnt=1
                while i+cnt in s:
                    cnt+=1
                large=max(large,cnt)
        return large

        