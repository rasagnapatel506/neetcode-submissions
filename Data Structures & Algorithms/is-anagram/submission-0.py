class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        di1={}
        di2={}
        for i in s:
            di1[i]=di1.get(i,0)+1
        for j in t:
            di2[j]=di2.get(j,0)+1
        if di1==di2:
            return True
        return False

        