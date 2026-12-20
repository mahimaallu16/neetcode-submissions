class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        d={}
        for item in strs:
            freq=[0]*26
            for i in item:
                freq[ord(i)-ord('a')]+=1
            tup=tuple(freq)
            if tup in d:
                d[tup].append(item)
            else:
                d[tup]=[item]
        return list(d.values())



        