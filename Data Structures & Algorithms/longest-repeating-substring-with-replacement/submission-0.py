class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq={}
        mlen=0
        mfreq=0
        l=0
        for r in range(len(s)):
            freq[s[r]]=freq.get(s[r],0)+1
            mfreq=max(mfreq,freq[s[r]])
            while (r-l+1)-mfreq>k:
                freq[s[l]]-=1
                l+=1
            mlen=max(mlen,r-l+1)
        return mlen
