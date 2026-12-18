class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for item in strs:
            s="".join(sorted(item))
            if s not in d:
                d[s]=[item]
            else:
                d[s].append(item)
        return list(d.values())