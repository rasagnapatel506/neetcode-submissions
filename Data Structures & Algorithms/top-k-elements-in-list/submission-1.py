class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        di={}
        for i in nums:
            di[i]=di.get(i,0)+1
        res=sorted(di.keys(),key = lambda x: di[x],reverse=True)
        return res[:k]
