class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sl = list(s)
        tl = list(t)
        tHash = {}
        sHash = {}

        for item in tl:
            tHash[item]= tHash.get(item, 0) + 1 

        for item in sl:
            sHash[item]=sHash.get(item,0)+1

        return tHash ==sHash

