class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        di={}
        res=[]
        for i in strs:
            st="".join(sorted(i))
            if st not in di:
                di[st]=[i]
            else:
                di[st].append(i)
        for vl in di.values():
            res.append(vl)
        return res


        